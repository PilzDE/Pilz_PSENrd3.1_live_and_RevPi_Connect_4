# (c) 2026 Pilz GmbH & Co. KG
# License CC0-1.0txt 

import paho.mqtt.client as mqtt
import json
import csv
import threading
import time
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.widgets import Button
import matplotlib.image as mpimg
from collections import defaultdict
from typing import Dict

# --------------------------- CONFIGURATION --------------------------- #
# This section defines the detection zones used for target monitoring, the visualization boundaries of the GUI,
# and the positions of the status text elements displayed within the application.
# All values are provided for demonstration purposes and should be adapted to the actual installation setup.

# Example detection zone coordinates [m]
ZONE_1 = {"x_min": 0.8, "x_max": 1.9, "y_min": 1.8, "y_max": 2.6}  # Inner zone (orange)
ZONE_2 = {"x_min": 0.8, "x_max": 1.9, "y_min": 0.82, "y_max": 2.6}  # Outer zone (blue)

# Example GUI limits [m]
# Defines the visible coordinate range of the visualization.
GUI_xmin = 0
GUI_xmax = 2.0
GUI_ymin = 0
GUI_ymax = 2.6

# Example status text positions [m]
# Defines the locations of the displayed status messages.
text1_x = -0.79
text1_y = 2.7
text2_x = 1.25
text2_y = 2.7

# This section contains the MQTT communication settings.
# Replace all example values with the parameters of your application.

# MQTT broker configuration
brokerIp = "localhost"
brokerPort = 8883

# Activate/deactivate target clustering by euclidean distance
USE_TARGET_CLUSTERING = True
MAX_DISTANCE = 0.4

# Path to the TLS certificate used for secure MQTT communication.
ca_certs = "</path/to/certs>/server.crt"  

# MQTT topic used to receive position data from all available PSENradar devices
subscribeTopic = "/PSENrd3/+/positionData"

log_file = "count_events.csv"

# --------------------------- GLOBAL STATE --------------------------- #
detObjects = []                             # List of currently tracked DetObject instances
xWerte, yWerte, uidLabels = [], [], []      # Scatter plot data: x/y positions and UID labels
objCounter = 0                              # Running count of persons inside the monitored zone
targetDetect = 0                            # Tracks current detected targets count
_state_lock = threading.Lock()              # Protects shared state between MQTT and GUI thread

# --------------------------- DATA MODEL --------------------------- #
class DetObject:
    """Represents a single tracked radar target with zone history."""
    def __init__(self, uid, x, y, timestamp):
        self.uid = uid                  # Unique target identifier [UID[0], UID[1]]
        self.x = x                      # Current x position [m]
        self.y = y                      # Current y position [m]
        self.prev_zone = None           # Zone from the previous update cycle
        self.current_zone = None        # Zone determined in the current update cycle
        self.timestamp = timestamp      # Timestamp of the last received position update

# --------------------------- UTILITY FUNCTIONS --------------------------- #
def in_zone(x, y, zone):
    """Return True if (x, y) lies within the given zone bounding box."""
    return zone["x_min"] <= x <= zone["x_max"] and zone["y_min"] <= y <= zone["y_max"]

def determine_zone(x, y):
    """Return the zone name ('ZONE_1' or 'ZONE_2') for position (x, y), or None if outside all zones."""
    # ZONE_1 (inner) is checked first because it is fully contained within ZONE_2
    if in_zone(x, y, ZONE_1):
        return "ZONE_1"
    elif in_zone(x, y, ZONE_2):
        return "ZONE_2"
    return None

def log_event(uid, timestamp, direction):
    """Append a zone-crossing event (ENTER or EXIT) to the CSV log file."""
    with open(log_file, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([uid, timestamp, direction])

def merge_unique_uid(targets):
    """
    Merge targets with indentical UID and average xyz + velocity.
    """

    if not targets:
        return []

    # Group all target reports by their UID tuple
    grouped = defaultdict(list)
    for target in targets:
        uid = tuple(target["UID"])
        grouped[uid].append(target)

    merged_targets = []

    for uid, group in grouped.items():
        # Average position and velocity across all reports for this UID
        x_mean = sum(t["xyz"][0] for t in group) / len(group)
        y_mean = sum(t["xyz"][1] for t in group) / len(group)
        z_mean = sum(t["xyz"][2] for t in group) / len(group)

        vx_mean = sum(t["velocity"][0] for t in group) / len(group)
        vy_mean = sum(t["velocity"][1] for t in group) / len(group)

        merged_targets.append({
            "xyz": [x_mean, y_mean, z_mean],
            "UID": list(uid),
            "velocity": [vx_mean, vy_mean]
        })

    return merged_targets

def cluster_targets(targets, max_distance=0.4):
    """
    Merge targets by clustering based on euclidean distance in x-y-plane.
    """

    if not targets:
        return []

    remaining = targets.copy()
    clusters = []

    # Use squared distance to avoid sqrt in the inner loop
    max_distance_sq = max_distance * max_distance

    # Single-linkage agglomerative clustering:
    # Grow each cluster by repeatedly absorbing any remaining target
    # that is within max_distance of at least one cluster member.
    while remaining:
        cluster = [remaining.pop(0)]    # Seed the cluster with the next unassigned target
        changed = True
        while changed:
            changed = False
            for target in remaining[:]:
                # Check if this target is close enough to any member of the current cluster
                if any(
                    (
                        (target["xyz"][0] - t["xyz"][0]) ** 2 +
                        (target["xyz"][1] - t["xyz"][1]) ** 2
                    ) <= max_distance_sq
                    for t in cluster
                ):
                    cluster.append(target)
                    remaining.remove(target)
                    changed = True      # A new member was added; re-scan remaining targets
        clusters.append(cluster)

    merged_targets = []

    for cluster in clusters:
        # Compute the centroid of all targets in this cluster
        x_mean = sum(t["xyz"][0] for t in cluster) / len(cluster)
        y_mean = sum(t["xyz"][1] for t in cluster) / len(cluster)
        z_mean = sum(t["xyz"][2] for t in cluster) / len(cluster)

        vx_mean = sum(t["velocity"][0] for t in cluster) / len(cluster)
        vy_mean = sum(t["velocity"][1] for t in cluster) / len(cluster)

        merged_targets.append({
            "xyz": [
                round(x_mean, 3),
                round(y_mean, 3),
                round(z_mean, 3)
            ],
            "UID": cluster[0]["UID"],                       # Representative UID: first target in cluster
            "velocity": [
                round(vx_mean, 3),
                round(vy_mean, 3)
            ],
            "count": len(cluster),                          # Number of raw targets merged into this cluster
            "mergedUIDs": [t["UID"] for t in cluster]       # All original UIDs contributing to this cluster
        })

    return merged_targets

# --------------------------- CORE LOGIC --------------------------- #
def update_objects(targets, timestamp, topicID):
    """
    Process a new set of radar targets for one update cycle.

    Steps:
      1. Clear plot data lists for this frame.
      2. If no targets are present, reset all state and return early.
      3. Deduplicate targets by UID (merge_unique_uid).
      4. Optionally cluster spatially close targets (cluster_targets).
      5. Update existing DetObject instances or create new ones.
      6. Rebuild plot data lists (xWerte, yWerte, uidLabels).
      7. Prune DetObjects that have not been seen for more than 2 seconds.
    """
    global detObjects, xWerte, yWerte, uidLabels, targetDetect, objCounter

    # Acquire lock to protect all shared state accessed by the GUI thread
    with _state_lock:
        # Step 1: Reset plot data for this frame
        xWerte.clear(); yWerte.clear(); uidLabels.clear()

        # Step 2: Handle empty or None targets — clear all tracked objects
        if not targets:
            targetDetect = 0
            detObjects.clear()
            return

        # Step 3: Merge duplicate UIDs from the same or multiple sensors
        targets = merge_unique_uid(targets)

        # Step 4: Optionally merge spatially close targets into single representatives
        if USE_TARGET_CLUSTERING:
            targets = cluster_targets(targets, max_distance=MAX_DISTANCE)

        for t in targets:
            uid, x, y = t["UID"], t["xyz"][0], t["xyz"][1]

            # Step 5a: Find an existing tracked object with the same UID
            obj = next((o for o in detObjects if o.uid == uid), None)

            if obj:
                # Update existing object: carry current zone to prev before overwriting
                obj.prev_zone = obj.current_zone
                obj.x, obj.y = x, y
                obj.current_zone = determine_zone(x, y)
                obj.timestamp = timestamp
            else:
                # Step 5b: First appearance of this UID — create a new DetObject
                obj = DetObject(uid, x, y, timestamp)
                obj.current_zone = determine_zone(x, y)
                detObjects.append(obj)

            # Step 6: Append position and label to plot data lists
            xWerte.append(x)
            yWerte.append(y)
            uidLabels.append(uid[0])

        targetDetect = len(xWerte)

        # Step 7: Remove objects not updated within the last 2 seconds (stale targets)
        detObjects = [o for o in detObjects if o.timestamp + 2 >= timestamp]

def process_counts():
    """
    Detect zone transitions for all tracked objects and update the occupancy counter.

    A transition from ZONE_1 → ZONE_2 is counted as ENTER (person enters monitored area).
    A transition from ZONE_2 → ZONE_1 is counted as EXIT  (person leaves monitored area).
    The counter floor is 0 — it will never go negative.
    After processing, prev_zone is reset to current_zone to prevent duplicate counts.
    """
    global objCounter
    for obj in detObjects:
        # Only process objects that have a recorded zone transition this cycle
        if obj.prev_zone and obj.current_zone and obj.prev_zone != obj.current_zone:
            if obj.prev_zone == "ZONE_1" and obj.current_zone == "ZONE_2":
                # Target moved from inner zone to outer zone → entering the monitored area
                objCounter += 1
                log_event(obj.uid, obj.timestamp, "ENTER")
            elif obj.prev_zone == "ZONE_2" and obj.current_zone == "ZONE_1":
                # Target moved from outer zone to inner zone → exiting the monitored area
                objCounter -= 1 if objCounter > 0 else 0
                log_event(obj.uid, obj.timestamp, "EXIT")
            # Reset after processing to prevent duplicate counts in subsequent frames
            obj.prev_zone = obj.current_zone

# --------------------------- MQTT HANDLER --------------------------- #
class mqtt_radar:
    """Manages the MQTT broker connection and dispatches incoming radar messages."""

    def __init__(self):
        # Set up MQTT client with TLS and register callbacks
        self.client = mqtt.Client()
        self.client.tls_set(ca_certs=ca_certs)
        self.client.tls_insecure_set(True)                      # For testing only! Disable in production
        self.client.username_pw_set("username", "password")     # Replace with actual broker credentials
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.connect(brokerIp, brokerPort, 60)
        self.device_targets: Dict[str, list] = {}               # Per-device target buffer: {DeviceID: [targets]}
        self.lock_thread = threading.Lock()                     # Serialises concurrent on_message calls

    def on_connect(self, client, userdata, flags, rc):
        """Called when the broker connection is established. Subscribe to the radar topic."""
        print("Connected with result code", rc)
        self.client.subscribe(subscribeTopic)

    def on_message(self, client, userdata, msg):
        """
        Called for every incoming MQTT message.

        Steps:
          1. Parse JSON payload; silently discard malformed messages.
          2. Extract DeviceID from the topic path.
          3. Store targets for this device and flatten all device buffers.
          4. Run update_objects() and process_counts() under the thread lock.
        """
        # Step 1: Parse payload — return early on any malformed message
        try:
            payload = json.loads(msg.payload)
            DeviceID = msg.topic.split('/')[2]      # Step 2: Extract sensor ID from topic
            targets = payload.get("targets")
            timestamp = payload["header"]["timestamp"][0]
        except (KeyError, IndexError, json.JSONDecodeError):
            return

        if not targets:
            targets = []

        with self.lock_thread:
            # Step 3: Update this device's target buffer
            self.device_targets[DeviceID] = targets
            # Flatten all per-device target lists into a single list for processing
            all_targets = [t for sensor in self.device_targets.values() for t in sensor]
            # Step 4: Update tracked objects and evaluate zone crossings
            update_objects(all_targets, timestamp, DeviceID)
            process_counts()

    def start(self):
        """Start the non-blocking MQTT background thread."""
        self.client.loop_start()

    def stop(self):
        """Disconnect from the broker and stop the background thread."""
        self.client.disconnect()
        self.client.loop_stop()

mqtt_rd = mqtt_radar()
mqtt_rd.start()

# --------------------------- GUI --------------------------- #
# Create the main figure and configure the plot axes
fig = plt.figure(clear=True)
ax = fig.add_subplot(1, 1, 1)
plt.get_current_fig_manager().set_window_title('Two-Zone Counter')
ax.set_xlim([GUI_xmin, GUI_xmax]);
ax.set_ylim([GUI_ymin, GUI_ymax]);

ax.set_aspect('equal')
ax.set_box_aspect(1)

ax.grid(True)

#Upload backround image: You can set your image as the background here. Your image must be in the same directory.
#background = mpimg.imread("XX.jpg")

#Show Backround 
#ax.imshow(
#background,
#extent=[GUI_xmin, GUI_xmax, GUI_ymin, GUI_ymax], aspect='auto', alpha=0.8, zorder=0)

# Draw zone rectangles as coloured overlays
ax.grid(True)
zone1_rect = plt.Rectangle((ZONE_1["x_min"], ZONE_1["y_min"]), ZONE_1["x_max"]-ZONE_1["x_min"], ZONE_1["y_max"]-ZONE_1["y_min"], color='orange', alpha=0.5)
zone2_rect = plt.Rectangle((ZONE_2["x_min"], ZONE_2["y_min"]), ZONE_2["x_max"]-ZONE_2["x_min"], ZONE_2["y_max"]-ZONE_2["y_min"], color='blue', alpha=0.3)
ax.add_patch(zone2_rect); ax.add_patch(zone1_rect)

# Status text handles for live counter display
handle_text1 = plt.text(text1_x ,text1_y , "0 target(s) detected", size=25, bbox=dict(boxstyle="round", fc="yellow"))
handle_text2 = plt.text(text2_x, text2_y, "0 target(s) counted", size=25, bbox=dict(boxstyle="round", fc="yellow"))

# Scatter plot artist for target positions
scat = ax.scatter([], [], edgecolors='gray', facecolors='red', alpha=1, s=60)

label_texts = []    # Holds active UID text annotations; cleared each frame

# --------------------------- RESET BUTTON --------------------------- #
def reset_counter(event):
    """Reset the occupancy counter to zero when the Reset button is clicked."""
    global objCounter
    objCounter = 0
    handle_text2.set_text(f"{objCounter} target(s) counted")
    fig.canvas.draw_idle()

#Button Position:[left, bottom, width, height]
button_ax = fig.add_axes([0.02, 0.02, 0.12, 0.06])  #
reset_button = Button(button_ax, 'Reset', color='lightgray', hovercolor='tomato')
reset_button.on_clicked(reset_counter)

# --------------------------- UPDATE GUI --------------------------- #
def update_gui(i):
    """
    Animation callback — called every 100 ms by FuncAnimation.

    Takes thread-safe snapshots of the shared state, then updates
    all GUI elements (status texts, scatter plot, UID labels).
    """
    # Snapshot shared state under lock to avoid race conditions with the MQTT thread
    with _state_lock:
        x_snap = list(xWerte)
        y_snap = list(yWerte)
        uid_snap = list(uidLabels)
        detected_snap = targetDetect
        counter_snap = objCounter

    # Update status text labels
    handle_text1.set_text(f"{detected_snap} target(s) detected")
    handle_text2.set_text(f"{counter_snap} target(s) counted")

    # Update scatter plot with current target positions
    data = np.stack((x_snap, y_snap), axis=1) if x_snap and y_snap else np.empty((0, 2))
    scat.set_offsets(data)

    # Remove previous UID annotations and redraw for current frame
    for txt in label_texts:
        txt.remove()
    label_texts.clear()

    for idx, uid in enumerate(uid_snap):
        txt = ax.text(x_snap[idx], y_snap[idx]+0.1, uid%100, fontsize=10, color='black')
        label_texts.append(txt)

    return scat

# Start the animation loop (interval=100 ms) and enter the GUI event loop
ani = animation.FuncAnimation(fig=fig, func=update_gui, interval=100, cache_frame_data=False)
plt.show()

# Clean up MQTT connection after the GUI window is closed
mqtt_rd.stop()
