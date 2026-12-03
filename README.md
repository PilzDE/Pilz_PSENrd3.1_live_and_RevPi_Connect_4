# PSENrd 3.1 live and RevPi Connect 4

<div style="display: flex; flex-direction: column; align-items: center;">
    <a href="https://www.pilz.com" rel="nofollow">
        <img src="/img/pilz-logo.png" alt="Pilz Logo">
    </a><br/>
</div>

## Exclusion of Liability

We have taken great care in compiling our application note. It contains information about our company and our products. All statements are made in accordance with the current status of technology and to the best of our knowledge and belief.
While every effort has been made to ensure the information provided is accurate, we cannot accept liability for the accuracy and entirety of the information provided, except in the case of gross negligence. In particular, all information on applicable standards, safety-related classifications and time characteristics should be viewed as provisional. In particular it should be noted that statements do not have the legal quality of assurances or assured properties.
We are grateful for any feedback on the contents.<br/>
May 2026<br/>
All rights to this publication are reserved by Pilz GmbH & Co. KG.
We reserve the right to amend specifications without prior notice. Copies may be made for the user’s internal purposes.
The names of products, goods and technologies used in this manual are trademarks of the respective companies. Please note the current information about the products, their licenses and registered trademarks in the documents listed in [Useful Documentation](#1-useful-documentation-and-links-to-third-party-websites).<br/>

## Industrial Security

To secure plants, systems, machines and networks against cyberthreats it is necessary to implement (and continuously maintain) an overall &#128279;[Industrial Security concept](https://www.pilz.com/en-INT/products/industrial-security) that is state of the art.
Perform a risk assessment in accordance with VDI/VDE 2182 or IEC 62443-3-2 and plan the security measures with care. If necessary, seek advice from<br/>
&#128279;[Pilz Customer Support](https://www.pilz.com/en-INT/support/technical-support).<br/>

## Definition of Symbols

Information that is particularly important is identified as follows:<br/>

>[!Caution]
>Advises about risks or negative outcomes of certain actions.

>[!Important]
>Key information users need to know to achieve their goal.

>[!Tip]
>Helpful advice for doing things better or more easily.

>[!Note]
>Useful information that users should know, even when skimming content.

## Contents and Setup steps

1.  [Useful Documentation and Links to Third-Party Websites](#1-useful-documentation-and-links-to-third-party-websites)<br/>
1.1 [Documentation from Pilz GmbH & Co. KG](#11-documentation-from-pilz-gmbh--co-kg)<br/>
1.2 [Documentation from Kunbus GmbH](#12-documentation-from-kunbus-gmbh)<br/>
1.3 [MQTT API Reference](#13-mqtt-api-reference)<br/>
1.3.1 [MQTT Topic: /PSENrd3/{deviceId}/positionData](#131-mqtt-topic-psenrd3deviceidpositiondata)<br/>
1.3.2 [MQTT Topic: /PSENrd3/{deviceId}/details](#132-mqtt-topic-psenrd3deviceiddetails)<br/>
1.3.3 [MQTT Topic: /PSENrd3/{deviceId}/commands - Reboot Command](#133-mqtt-topic-psenrd3deviceidcommands---reboot-command)<br/>
2.  [Hardware and Software Used](#2-hardware-and-software-used)<br/>
2.1 [Pilz Products](#21-pilz-products)<br/>
2.2 [Kunbus products](#22-kunbus-products)<br/>
2.3 [Third-party products](#23-third-party-products)<br/>
2.4 [Structure of the Application (schematic)](#24-structure-of-the-application-schematic)<br/>
3.  [Preface](#3-preface)<br/>
4.  [Application Description](#4-application-description)<br/>
5.  [First Steps with RevPi Connect 4](#5-first-steps-with-revpi-connect-4)<br/>
5.1 [Password](#51-password)<br/>
5.2 [Instructions for changing the keyboard settings](#52-instructions-for-changing-the-keyboard-settings)<br/>
5.3 [Automated Installation and Configuration](#53-automated-installation-and-configuration)<br/>
5.4 [Update System Packages](#54-update-system-packages)<br/>
5.5 [Using the Firewall](#55-using-the-firewall)<br/>
6.  [Install Mosquitto and Mosquitto Clients](#6-install-mosquitto-and-mosquitto-clients)<br/>
6.1 [Create certificates (optional)](#61-create-certificates-optional)<br/>
6.2 [Create Users and Passwords for Broker Access ](#62-create-users-and-passwords-for-broker-access)<br/>
6.3 [Create an ACL (Access control list)](#63-create-an-acl-access-control-list)<br/>
6.4 [Configure the Mosquitto Broker](#64-configure-the-mosquitto-broker)<br/>
6.5 [Start Mosquitto Service](#65-start-mosquitto-service)<br/>
7.  [Setup and Configuration of the NTP Server](#7-setup-and-configuration-of-the-ntp-server)<br/>
8.  [Wi-Fi Configuration with WPA2 Support](#8-wi-fi-configuration-with--wpa2-support)<br/>
8.1 [Install dnsmasq](#81-install-dnsmasq)<br/>
8.2 [Set Up Wi-Fi Connection](#82-set-up-wi-fi-connection)<br/>
8.3 [Set up Wi-Fi and BT](#83-set-up-cockpit-revpi-connect-4-wi-fi-and-bt)<br/>
9.  [Testing Data Exchange](#9-testing-data-exchange)<br/>
10. [Integration of a Python Program](#10-integration-of-a-python-program)<br/>
10.1 [Work with a USB Stick](#101-work-with-a-usb-stick)<br/>
10.2 [Install additional Python packages and graphical packages](#102-install-additional-python-packages-and-graphical-packages)<br/>
10.3 [Start the GUI in the graphical interface](#103-start-the-gui-in-the-graphical-interface)<br/>
11. [Work with Remote Desktop Connection (RDP)](#11-work-with-remote-desktop-connection-rdp)<br/>
11.1 [Create a New network IP Address](#111-create-a-new-network-ip-address)<br/>
11.2 [Install xrdp and xorg xrdp](#112-install-xrdp-and-xorg-xrdp)<br/>
11.3 [Using the Remote Desktop Connection](#113-using-the-remote-desktop-connection)<br/>
12. [License Information](#12-license-information)<br/>

## 1. Useful Documentation and Links to Third-Party Websites

Reading the documentation listed below is necessary to understanding this application.<br/>
The availability of the software used, and its safe operation is assumed as a prerequisite for the user.<br/>
<br/>
The scenario described below illustrates a possible application example for using the Pilz product PSENrd 3.1 live in conjunction with a third-party system. For further information on the third-party system, please refer to the documentation provided by the respective manufacturer. The links provided refer to external third-party content. The respective provider is solely responsible for the content, timeliness, and availability of that content.

### 1.1 Documentation from Pilz GmbH & Co. KG

|Nr.| Description | Part number/ Download|
|---| ------------| ---------------------|
| 1 | Pilz international website, download section | &#128279;[www.pilz.com >EN Support >Downloads](https://www.pilz.com/en-INT/support/downloads)<br/>&#128279;[www.pilz.com > DE Support > Downloads](https://www.pilz.com/de-INT/support/downloads)<br/> |
| 2 | Operating manual of PSEN rd3.1 live| &#128279;[www.pilz.com >EN Operat.Man. 1006933-01](https://www.pilz.com/en-INT/search#currentPage=1&SEARCH=1006933)<br/>&#128279;[www.pilz.com >DE Operat.Man. 1006933-01](https://www.pilz.com/de-INT/search#currentPage=1&SEARCH=1006933) |

### 1.2 Documentation from Kunbus GmbH
|Nr.| Description | Part number/ Download|
|---| ------------| ---------------------|
| 1 | Product Description of RevPi Connect 4 |&#128279;[www.revolutionpi.com >EN](https://revolutionpi.com/en/docs/revpi-connect-4)<br/>&#128279;[www.revolutionpi.com >DE](https://revolutionpi.com/de/docs/revpi-connect-4)<br/> |

<!--screenshot unter PSENrd_3 -> Documents -> Screenshot_GitHub_Appl_with_RevPi4 RevPi Connect 4_en_docs_.png and RevPi Connect 4_de_docs.png -->

### 1.3 MQTT API Reference

#### Overview

The topic `/PSENrd3/{deviceId}/positionData` is the primary application data topic of PSEN rd3.1 live. It carries the position data of all currently detected objects, published continuously (every 200 ms) by the device during normal operation.<br/>

To receive data from multiple sensors simultaneously in a multi-sensor setup, subscribe to the wildcard topic:
```
/PSENrd3/+/positionData
```
The `+` wildcard matches any single topic level, allowing data from all device IDs to be received. Note: The actual `deviceId` can be extracted from the received topic string by splitting on `/` and reading index `[2]` (see sample code).<br/>

#### Device ID and MAC Address

The `{deviceId}` used in all MQTT topics corresponds to the device's Wi-Fi MAC address, written **without separators** and in **uppercase letters**. The MAC address is printed on the back of the device.<br/>

>[!Note]
> MQTT topics are case-sensitive. The device ID must always use uppercase letters, regardless of how the MAC address is printed on the label.<br/>

| Data | Example |
|---|---|
| MAC address (as printed) | `12:34:56:78:ab:cd` |
| Device ID (MQTT topic) | `12345678ABCD` |

---

### 1.3.1 MQTT Topic: `/PSENrd3/{deviceId}/positionData`

**Direction:** RECEIVE (published by the device, consumed by the client)\
**Description:** Position data calculated by the device. Published continuously during operation (every 200 ms).

**Wildcard subscription**:
```
/PSENrd3/+/positionData
```
#### Field Overview (Quick Reference)

| Field | Type | Description |
|---|---|---|
| `header.timestamp` | number[2] | Device timestamp: `[seconds, nanoseconds]` |
| `header.iframe` | number | Incrementing frame counter (always incremented by 2) |
| `header.version` | number[2] | Protocol version, e.g. `[1, 0]` |
| `header.crc` | number | _Currently not used, always `0`_ |
| `header.targetCount` | number | Number of entries in the `targets` array (0–20). `0` = no targets detected. |
| `targets[n].xyz` | number[3] | Position in meters: `[x, y, z]` relative to the sensor |
| `targets[n].UID` | number[2] | Unique 64-bit target ID, split into two 32-bit values. |
| `targets[n].velocity` | number[2] | Velocity in m/s: `[Vx, Vy]` |

>[!Tip]
> `targets` is `null` when `targetCount` is `0`.

#### Example (one target detected):

```json
{
  "header": {
    "crc": 0,
    "iframe": 6936,
    "targetCount": 1,
    "timestamp": [1711382649, 312070540],
    "version": [1, 0]
  },
  "targets": [
    {
      "UID": [454164765, 278404358],
      "velocity": [0.164, -0.269],
      "xyz": [-0.496, 0.440, 0.857]
    }
  ]
}
```

---

### 1.3.2 MQTT Topic: `/PSENrd3/{deviceId}/details`

**Direction:** RECEIVE (retained message, published by the device)\
**Description:** Returns a retained message with the current device details. Available immediately on subscription.

#### Field Overview (Quick Reference)

| Field | Type | Description |
|---|---|---|
| `deviceId` | string | Full device identifier (e.g. `"A8032A62DA74"`) |
| `wifiMAC` | string | Wi-Fi MAC address of the device (e.g. `"A8032A62DA74"`) |
| `versionName` | string | Currently running firmware version, stated as internal classifier (e.g. `"pecan-v0.2.20"`) |
| `factoryVersionName` | string | Factory-installed firmware version, stated as internal classifier (e.g. `"pecan-v0.2.19"`) |

#### Example Payload

```json
{
  "deviceId": "A8032A62DA74",
  "wifiMAC": "A8032A62DA74",
  "versionName": "pecan-v0.2.20",
  "factoryVersionName": "pecan-v0.2.19"
}
```
---

### 1.3.3 MQTT Topic: `/PSENrd3/{deviceId}/commands` - Reboot Command

**Direction:** SEND (client publishes to device)\
**Description:** Triggers a device reboot into the specified operating mode.

#### Field Overview (Quick Reference)

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes | Must be `"Reboot"` |
| `rebootToMode` | string | yes | Target mode after reboot. Allowed values: `"Operational"` |

#### Example Payload

```json
{
  "type": "Reboot",
  "rebootToMode": "Operational"
}
```

<!--screenshot unter PSENrd_3 -> Documents -> Screenshot_GitHub_Appl_with_RevPi4 RevPi Connect 4_en_docs_.png and RevPi Connect 4_de_docs.png -->

## 2. Hardware and Software used

### 2.1 Pilz Products

|Nr.| Description | Order number| Version| Quantity|
|---| ------------|-------------| -------| --------|
| 1 | PSENrd      | 6B000017    |  3.1   |    1    |
| 2 | PSEN op cable axial M12 5-pole, 3m| 630310 | - | 1 |

### 2.2 Kunbus Products

|Nr.| Description | Order number| Version| Quantity|
|---| ------------|-------------| -------| --------|
| 1 | RevPi Connect 4| 100380   |  4     |    1    |

> [!IMPORTANT]
> The application uses the RevPi Connect 4 (100380) because it provides an integrated Wi-Fi interface and antenna connection.<br/> 

### 2.3 Third-party Equipment

|Nr.| Description | Order number| Version| Quantity|
|---| ------------|-------------| -------| --------|
| 1 |   Monitor   |      -      |    -   |    1    |
| 2 |   Keyboard  |      -      |    -   |    1    |
| 3 |   Mouse     |      -      |    -   |    1    |
| 4 | Micro-HDMI adapter |  -   |    -   |    1    |
| 5 | HDMI cable for the Monitor| -  | - |    1    |
| 6 | Antenna (optional)|   -   |    -   |    1    |
| 7 | Ethernet cable |      -   |    -   |    1    |

### 2.4 Structure of the Application (schematic)

<div style="display: flex; flex-direction: column; align-items: center;">
        <img src="/img/RevPI4_and_PSENrd3_1_live.png" alt="Structure of the application (schematic)" width="800">
    </a><br/>
</div>

## 3. Preface

This application note describes the commissioning process of a PSENrd 3.1 togehter with a RevPi Connect 4. Both devices communicate via MQTT.
Data is transmitted from the PSENrd 3.1 to the integrated access point of the RevPi Connect 4. This data is then processed by the provided Python application.<br/>
The basic configuration procedure is presented step by-step, primarily using command-line instructions. The operating system used is Debian GNU/Linux 12 Bookworm (bookworm-arm64.img). &#128279;[www.revolutionpi.com >Operating System-Images](https://revolutionpi.com/en/docs/revpi-bookworm)<br/> 

<!--screenshot unter PSENrd_3 -> Documents -> Screenshot_GitHub_Appl_with_RevPi4 -> revolutionpi.com_en_docs_revpi_bookworm.png -->

> [!IMPORTANT]
> This document only describes the procedure for using the RevPi Connect 4 (100380) and PSENrd 3.1 (6B000017) and does not constitute technical documentation on the general use of the operating system Linux and the programming language Python. The operating system and the programming language are basic requirements for this application.

## 4. Application Description

The example here shows people counting to determine whether one or more people are present in a monitored area.<br/>

There are several requirements for the implementation of this application:<br/>

+ Data transmission takes place via MQTT.<br/>
+ Evaluation of the sensor data in the RevPi Connect 4 in real time.<br/>
+ Detection and counting of persons within a defined area.<br/>
+ All persons detected by the PSENrd 3.1 sensor are detected and processed by the RevPi Connect 4.<br/>

Non-functional requirements:<br/>

+ Stability and reliability of the system.<br/>
+ Simple installation, configuration, and maintenance of the operating system on the RevPi Connect 4.<br/>

The structure of the system and components is based on:<br/>
[2.4 Structure of the application (schematic)](#24-structure-of-the-application-schematic)<br/>

## 5. First Steps with RevPi Connect 4

### 5.1 Password 

> [!Important]
> Depending on how this network access is secured, strangers may also be able to log into the device and gain access to data and all functions. Therefore, always choose a
<ins>"strong"</ins> password and work in "headless" mode, i.e. only access the network from devices that you know. Unknown devices could, for example, log keystrokes and thus spy on your login data. 

+ First of all, connect the RevPi Connect 4 to a monitor. A micro HDMI is available on the RevPi Connect 4.<br/>
+ Connect a keyboard via the RevPi Connect 4 USB ports.<br/>
+ Start the RevPi Connect 4 with the 24VDC supply. The RevPi Connect 4 then boots up.<br/>
+ Open the Cockpit. Please follow for this topic the instructions Configuration with Cockpit &#128279;[Configuration with Cockpit](https://revolutionpi.com/en/docs/cockpit)<br/>
+ Follow the instructions under accounts and password management &#128279;[Accounts and Password Management](https://revolutionpi.com/en/docs/cockpit#accounts)<br/>
+ Follow the instructions under changing password &#128279;[Changing Password](https://revolutionpi.com/en/knowledge/login-via-terminal#change-pswd)<br/>

<!--screenshot unter PSENrd_3 -> Documents -> Screenshot_GitHub_Appl_with_RevPi4 -> revolutionpi.com_en_docs_cockpit.png -->
<!--screenshot unter PSENrd_3 -> Documents -> Screenshot_GitHub_Appl_with_RevPi4 -> revolutionpi.com_en_docs_cockpit_accounts.png -->
<!--screenshot unter PSENrd_3 -> Documents -> Screenshot_GitHub_Appl_with_RevPi4 -> revolutionpi.com_en_knowledge_login_via_terminal_change_pswd.png -->

> [!Tip]
> When you enter a password, the letters and special characters are not displayed.

> [!Tip]
> The letter l (small L) can easily be confused with the number 1 (one). Make sure you use the correct character.<br/>

### 5.2 Instructions for changing the keyboard settings

+ Open the Cockpit.
+ Configure your time zone under Regional Settings.

> [!Tip]
> On the English keyboard, the character - (hyphen) corresponds to the character ? (question mark). Make sure you take this into account when entering.

> [!Tip]
> Verify that the setting works. For example press Y or Z.

### 5.3 Automated Installation and Configuration

> [!Tip]
> Connect your RevPi Connect 4 to the Internet for the first time via the Ethernet interface.

+ Open the Cockpit.
+ Under Tools you can open Terminal.
+ In the next steps, the work will be done in the terminal.


As an alternative to manually performing the steps described in this document, an installation script is available. This script automates the installation of all required packages as well as the configuration of the necessary services and components.<br/>
To do this, use the “Installation_and_Configuration_Script.sh” script. You can find the script in the table. Please follow the instructions in the script. These are commented out with a hashtag "#".<br/>

+ Once you have finished making changes to the script. For example place the script in your home directory in your Linux system. Follow the instructions under [10.1 Work with USB-Stick](#101-work-with-usb-stick) and replace the file name there as appropriate. Start at the point "Insert your USB stick into one of the two USB ports. Check the name of the USB with the command:"

+ Go to the folder where your script is located.
+ Run the following command:
```
chmod +x Installation_and_Configuration_Script.sh
```
```
sudo ./Installation_and_Configuration_Script.sh
```
+ It will take about 10 minutes for the script to complete the installations and configurations.

+ Once the script is finished, you no longer need to perform the following steps. This script handled them automatically. The remaining steps are important only for verification purposes.

+ Please proceed to Step [8.3 Set up Cockpit-RevPi Connect 4 Wi-Fi and BT](#83-set-up-cockpit-revpi-connect-4-wi-fi-and-bt), and follow the remaining steps.

### 5.4 Update System Packages

+ Follow the instructions under Firmware Updates for Expansion Modules &#128279;[Firmware Updates for Expansion Modules](https://revolutionpi.com/en/docs/firmware-updates)

<!--screenshot unter PSENrd_3 -> Documents -> Screenshot_GitHub_Appl_with_RevPi4 ->  revolutionpi.com_en_docs_firmware_Update.png-->

### 5.5 Using the Firewall 

+ Follow the instructions under Firewall &#128279;[Firewall](https://revolutionpi.com/en/knowledge/firewall)

<!--screenshot unter PSENrd_3 -> Documents -> Screenshot_GitHub_Appl_with_RevPi4 ->  revolutionpi.com_en_docs_firewall.png-->

## 6. Install Mosquitto and Mosquitto Clients
<!--[Text for Mosquitto and mqtt here]-->
+ Install Mosquitto and Mosquitto-Clients:
```
sudo apt-get install mosquitto mosquitto-clients
```
### 6.1 Create certificates (optional)

> [!Tip]
> This step is required only when using self-signed certificates.

+ Install OpenSSL:
```
sudo apt-get install openssl
```
1. Create a folder on your broker/server for example in your home directory in which you save the Certificates:<br/>
```
mkdir certs
```
```
cd certs
```
2. Create a private key:
```
openssl genrsa -out server.key 2048
```
> [!Note]
> create a private RSA-key with 2048 bit.

3. Create certificate signing request (CSR):
```
openssl req -new -key server.key -out server.csr
```
> [!Note]
> You will be asked for information such as country, organization, common name (IP address).

4. Create self-signed certificate: 
```
openssl x509 -req -days 365 -in server.csr -signkey server.key -out server.crt
```
Creates a certificate that is valid for 365 days.

### 6.2 Create Users and Passwords for Broker Access 
```
sudo mosquitto_passwd -c /etc/mosquitto/passwd PSENrd3_sensor
```
```
sudo mosquitto_passwd -b /etc/mosquitto/passwd PSENrd3_admin <password for that user>
```
```
sudo mosquitto_passwd -b /etc/mosquitto/passwd PSENrd3_consumer <password for that user>
```
> [!Tip]
> We recommend using the suggested usernames. The less-than signs and greater-than signs, "<>" do not need to be written.

> [!Note]
> -c: create a new password file (overwrites an existing file).<br/>
  -b: sets the user and password directly in the command (password in plain text)

> [!Important]
> If you used different usernames, please customize the usernames in the step [6.3 Create an ACL list](#63-create-an-acl-access-control-list)

### 6.3 Create an ACL (Access control list)

1. Create an ACL-File:<br/>
```
sudo nano /etc/mosquitto/aclfile
```
2. Write the ACL-Rules in the ACL-File:
```
# PSENrd3_sensor: Read (commands, config, details, positionData); Write (details, positionData, handoff)
user PSENrd3_sensor
topic read /PSENrd3/+/commands
topic read /PSENrd3/+/handoff
topic read /PSENrd3/+/config
topic read /PSENrd3/+/details
topic read /PSENrd3/+/positionData
topic write /PSENrd3/+/details
topic write /PSENrd3/+/positionData
topic write /PSENrd3/+/handoff

# PSENrd3_admin: Read (commands, config, details, positionData); Write (commands, config)
user PSENrd3_admin
topic read /PSENrd3/+/commands
topic read /PSENrd3/+/config
topic read /PSENrd3/+/details
topic read /PSENrd3/+/positionData
topic write /PSENrd3/+/commands
topic write /PSENrd3/+/config

# PSENrd3_consumer: Read (details, positionData)
user PSENrd3_consumer
topic read /PSENrd3/+/details
topic read /PSENrd3/+/positionData
```
> [!Important]
> If you used another usernames, please customize the usernames in the ACL-File.

### 6.4 Configure the Mosquitto Broker

1. Open the mosquitto configuration-file:<br/>
```
sudo nano /etc/mosquitto/mosquitto.conf
```
2. Add the following lines:<br/>
```
listener 8883

cafile </path/to/certs>/ca.crt
certfile </path/to/certs>/server.crt
keyfile </path/to/certs>/server.key

require_certificate false
use_identity_as_username false
allow_anonymous false

password_file /etc/mosquitto/passwd
acl_file /etc/mosquitto/aclfile
```
> [!Important]
> Make sure that you enter the correct path to the <ins>certs</ins> folder where the certificates can be found.<br/>
> **cafile </path/to/certs>/ca.crt**, this configuration line is only used if an existing certificate is available.

> [!Tip]
> The less-than signs and greater-than signs, "<>" do not need to be written.

### 6.5 Start Mosquitto Service
```
sudo systemctl start mosquitto
```
```
sudo systemctl enable mosquitto
```
```
sudo systemctl status mosquitto
```
> [!Note]
> If the mosquitto service shows an error on starting then it could be that you should make sure that the certificates have the correct permissions and are readable for the Mosquitto service. To do that you can try:

> [!Important]
> You do not need the first command line if you are using a self-signed CA certificate.
```
sudo chown mosquitto:mosquitto </path/to/certs>/ca.crt
```
```
sudo chown mosquitto:mosquitto </path/to/certs>/server.crt
```
```
sudo chown mosquitto:mosquitto </path/to/certs>/server.key
```
```
sudo systemctl restart mosquitto
```
> [!Tip]
> The less-than signs and greater-than signs, "<>" do not need to be written.

## 7. Setup and Configuration of the NTP Server

+ Follow the instructions under NTP &#128279;[Network Time Protocol](https://revolutionpi.com/en/knowledge/ntp)

<!--screenshot unter PSENrd_3 -> Documents -> Screenshot_GitHub_Appl_with_RevPi4 ->  revolutionpi.com_en_doc_ntp.png-->

## 8. Wi-Fi Configuration with  WPA2 Support

### 8.1 Install dnsmasq

+ To enable the automatic connection of WiFi devices, we need the dnsmasq package, which acts as a DHCP server.

Install package:
```
sudo apt install dnsmasq
```
>[!Tip]
> Confirm with Y key.

+ Open the configuration file: 
```
sudo nano /etc/dnsmasq.conf
```
+ Add the following example configuration in this file: (scroll all the way down with the down button)
```
interface=wlan0
dhcp-range=192.168.0.50,192.168.0.150,12h
```
+ Save the config.file and exit to start dnsmasq:
```
sudo systemctl restart dnsmasq
```
```
sudo systemctl enable dnsmasq
```
+ Check the status of the dnsmasq service:
```
sudo systemctl status dnsmasq
```
+ The status shows you that the dnsmasq service is active.

### 8.2 Set Up Wi-Fi Connection 

>[!Important]
>To use a secure WLAN network, please install the hostapd package. This is required to use the WPA2 security protocol. The procedure is explained in detail in the following section.

+ Install packages:
```
sudo apt update
```
```
sudo apt upgrade
```
```
sudo apt install hostapd
```
hostapd is a package that allows the RevPi Connect 4 to operate as a Wi-Fi access point and ensures the use of the WPA2 protocol. <br/>

+ Create a configuration file:
```
sudo nano /etc/hostapd/hostapd.conf
```
+ Please write the following settings in this file:
```
interface=wlan0
driver=nl80211
ssid=<YourNetworkName>
hw_mode=g
channel=6
wmm_enabled=1
macaddr_acl=0
auth_algs=1
ignore_broadcast_ssid=0
wpa=2
wpa_passphrase=<YourPassword>
wpa_key_mgmt=WPA-PSK
wpa_pairwise=TKIP
rsn_pairwise=CCMP

ap_max_inactivity=5
disassoc_low_ack=1
```
> [!Tip]
> The less-than signs and greater-than signs, "<>" do not need to be written.

>[!Note]
>In your application, make sure that the settings for commissioning are sufficiently secure (security).<br/>

+ Save the file and exit.

>[!Note]
>After installation, the hostapd service is hidden by default on many systems. This prevents the access point from being started accidentally before network configuration is complete. Before putting the system into operation, the service must therefore first be unhidden and and then enabled and started.

+ Please unmask the hostapd service using the following command:
```
sudo systemctl unmask hostapd 
```
+ Enable the hostapd service with: 
```
sudo systemctl enable hostapd
```
+ Start the hostapd service:
```
sudo systemctl start hostapd
```
+ Control the status of hostapd:
```
sudo systemctl status hostapd
```
+ Create a new file for the Configuration of wlan0:
```
sudo nano /etc/network/interfaces.d/wlan0
```
+ Please write the following settings in this new file:<br/> (The following settings are an example, please use your IP addresses)
```
auto wlan0
iface wlan0 inet static
    address 192.168.0.1
    netmask 255.255.255.0
    network 192.168.0.0
    broadcast 192.168.0.255
```    
+ Save the file and exit.<br/>

The next step is to create a new file in the NetworkManager folder. Please follow the instructions.

>[!Note]
>The 99-unmanaged-devices.conf file is used to configure certain network devices so that they are ignored by NetworkManager. This setting ensures that wlan0 is managed independently of NetworkManager.

+ Create the following configuration file:
```
sudo nano /etc/NetworkManager/conf.d/99-unmanaged-devices.conf
```
+ Please write the following settings in this file:
```
[keyfile]
unmanaged-devices=interface-name:wlan0

[device]
wifi.scan-rand-mac-address=no
```
+ Save the file and exit.

+ Please restart the NetworkManager:
```
sudo systemctl restart NetworkManager.service
```
+ Control the status of the NetworkManager to see if it is activated.
```
sudo systemctl status NetworkManager.service
```
>[!Note]
>The configured access point is restricted to WPA2 authentication.

### 8.3 Set up Cockpit-RevPi Connect 4 Wi-Fi and BT

Please follow for this topic the instructions Configuration Wi-fi and BT. &#128279;[Set up Wi-Fi and BT](https://revolutionpi.com/en/docs/revpi-connect-4#wlan-bt)

<!--screenshot unter PSENrd_3 -> Documents -> Screenshot_GitHub_Appl_with_RevPi4 ->  revolutionpi.com_en_docs_wlan_bt.png-->

>[!Tip]
>When you connect the Wi-Fi the first time, verify in Network Manager "sudo nmtui" whether the RevPi Connect 4 find your desired Wi-Fi. This Tip belongs to the subitem [5.3 Update System packages](#53-update-system-packages).

>[!Tip]
>Use a Wi-Fi endpoint device, e.g. a smartphone, and check whether you can see the new Wi-Fi connection in your Wi-Fi settings. Click on it and connect and see if you are then in the Wi-Fi. You can see this by the checkmark and the Wi-Fi icon.

## 9. Testing Data Exchange 

First, verify that the Mosquitto broker is running correctly on the access point by using the following commands. To perform this test, open two terminal windows.<br/>

+ In the first terminal window, start the subscriber:
```
mosquitto_sub -p 8883 -h <IP address> --cafile </path/to/certs>/server.crt -t 'test/topic' -v
```
+ In the second terminal window, start the publisher: 
```
mosquitto_pub -p 8883 -h <IP address> --cafile </path/to/certs>/server.crt -t 'test/topic' -m 'Hello Mosquitto'
```
If the MQTT broker is configured correctly, the message "Hello Mosquitto" should be displayed in the subscriber terminal window after executing the publisher command.<br/>

[!Important]
>Before you start exchanging data, please read the operating manual, especially Section 7.2.1.1, "MQTT Broker certificates".


+ You can start by checking whether you can connect the RevPi Connect 4 system to the PSENrd 3.1. First restart the RevPi Connect 4:
```
sudo reboot
```
>[!Tip]
>General tip, restarting the system is very important for many new installations. Restart the RevPi Connect 4 from time to time.

>[!Tip]
>Again, remember the synchronization time of the NTP service.

+ The tail -f command is used to display the last lines of a file in real time. If you use it with Mosquitto, you can monitor the log file of the Mosquitto broker to see current activities and messages.
```
sudo tail -f /var/log/mosquitto/mosquitto.log
```
+ You can find for example the information in the table:

New client connection from IP address: Portnumber as ID (p2, c1, k120).

+ The next step is to press Ctrl + C to exit the currently running command or process and return to the command line to enter new commands.
+ We need the first test whether the sensor sends data to the RevPi Connect 4.
```
mosquitto_sub -p 8883 -h <IP address> --cafile </path/to/certs>/server.crt -t '/PSENrd3/<ID OF YOUR SENSOR>/positionData' -u <username> -P <password> 
```
>[!Important]
>If you already have an existing certificate, please replace "sever.crt" to "ca.crt" and specify the path to "ca.crt".

>[!Tip]
>Use your wlan0 IP address for this command.

>[!Tip]
>For the Path to your CA file, use your lines from the point [6.4 Configurate Mosquitto Broker](#64-configurate-mosquitto-broker).

>[!Tip]
>You will find the 12-digit ID on the back of the sensor (The MAC address without colon and capital letters).

>[!Tip]
>Use for username and password your settings from point [6.2 Create users and passwords for accessing to the broker](#62-create-users-and-passwords-for-accessing-to-the-broker).

> [!Tip]
> The less-than signs and greater-than signs, "<>" do not need to be written.

+  Position data should then gradually appear on your shell.

## 10. Integration of a Python Program   

>[!Note]
>A graphical Python application was developed for this use case. The application visualizes detected persons and provides a real-time people counting function. The corresponding source code can be found in the table at the top of this repository.
>The following description explains how to deploy the application on a RevPi Connect 4. The procedure is described step by step.
 
### 10.1 Work with a USB Stick

>[!Important]
>Make sure that the USB stick comes from a trustworthy source and has not previously been used on potentially compromised systems. The USB stick should be checked or reformatted before use to help ensure maximum security.

>[!Note]
> Please download the Python script (.py) from the table above and copy it to your USB storage device.

+ Python is already installed on the operating system. The currently installed Python version can be displayed using the following command:
```
python3 --version
```
+ Create a new folder for your Python program for example in your home directory:
```
mkdir ~/my_python_program
```
+ Insert your USB stick into one of the two USB ports. Check the name of the USB with the command:
```
lsblk
```
>[!Tip]
>The last column (MOUNTPOINTS) shows the mount point of the USB device.  

+ Create a folder for your USB Devices under the media directory: 
```
sudo mkdir /media/usb
```
+ Mount the USB storage device to your system:
```
sudo mount /dev/sda1 /media/usb
```
+ Copy the Python script (.py) in this new folder:
```
sudo cp /media/usb/Pilz_Sample_Counting_Mate.py /home/pi/my_python_program
```
+ After copying your program, unmount the USB stick:
```
sudo umount /dev/sda1
```
The next step is to update the certificate path in the Python program. Follow the instructions marked with a # in the script.<br/>

+ Open the Python program:
```
sudo nano /home/pi/my_python_program/Pilz_Sample_Counting_Mate.py
```
+ Read the instructions marked with a # in the Python script.

+ Save the file and exit.

### 10.2 Install additional Python packages and graphical packages 

>[!Note]
>When you used the Installation_and_Configuration_Script.sh then you no longer need this installations.

For the sample Python program you need a Python package for installation for execution.<br/>
+ Install tkinter:
```
sudo apt-get install python3-tk
```
+ Install matplotlib:
```
sudo apt-get install python3-matplotlib
```
>[!Tip]
>Confirm both installations with Y.

Several steps are required for the graphical interface.

+ Open the file bash.bashrc:
```
sudo nano /etc/bash.bashrc
```
+ Write the line "export DISPLAY=:0.0" at the bottom after the content of this file.<br/>
```
export DISPLAY=:0.0
```
+ Save the file and exit.
+ Restart this file:
```
source /etc/bash.bashrc
```
+ Control whether the $DISPLAY variable is set correctly:
```
echo $DISPLAY
```
+ This command should return :0.0.

+ Next step is to install the so called X Server for the graphical window of your Linux system.
```
sudo apt update
```
```
sudo apt upgrade
```
```
sudo apt install xorg
```
>[!Tip]
>Requests that are answered with y or n must continue with y. Press q if when asked.

### 10.3 Start the GUI in the graphical interface
+ Start the graphical interface with:
```
startx
```
+ A new window with a black background will open. Right-click to open the menu,<br/> then select Application → System → UXTerm.
+ A new terminal window with a command line will open
+ Change into the directory: 
```
cd /home/pi/my_python_program
```
+ Execute the Python program:
```
sudo python3 Pilz_Sample_Counting_Mate.py
```
<!--+ You should now see a yellow GUI with a gray range area showing whether your sensor is connected. You have a counter in the yellow area.-->

## 11. Work with Remote Desktop Connection (RDP)

In this description, you will use the system via Remote Desktop at your workstation with an Ethernet connection. The requirement for this is that you need a terminal program for example PuTTY. The Remotdesktop- Connection is available on a Windows PC by default.<br/>
>[!Important]
>Observe the specifications of commissioning (security) for your application, in particular the removal of the separation of networks with different IP addresses. 

### 11.1 Create a New Network IP Address

First of all, you need a new network IP address for the Remote Desktop Connection. For example change the third number in your IP address, as before. The reason in this case is, if you have the IP address in the same network the WLAN connection will be interrupted between PSENrd 3.1 and RevPi Connect 4.<br/> 

+ Please use the Network Manager:
```
sudo nmtui
```
+ Select the option edit a connection.
+ In this case select under Ethernet the first wired connection.
+ Enter the automatic behind the IPv4 configuration and select manual.
+ One line will show up for the new IP address.
+ Please enter your Ethernet IP address in this line. For example 192.168.1.109/24.
+ Then you can click OK in the right corner.
+ Reboot the system:
```
sudo reboot
```

### 11.2 Install xrdp and xorg xrdp

>[!Note]
>When you used the Installation_and_Configuration_Script.sh then you no longer need this Installations.

+ Install the packages xrdp and xorg xrdp:
```
sudo apt install xrdp xorgxrdp
```
+ Reboot the system:
```
sudo reboot
```
<!--
>[!Tip]
>Integrate the Port Number 3389/tcp in the rules list of ufw. The Port number is the typical standard Port number of the RDP (Remote Desktop Protokoll) from Windows.
 ```
 sudo ufw allow 3389/tcp
 ```
-->
### 11.3 Using the Remote Desktop Connection

Connect the RevPi Connect 4 to your laptop via Ethernet cable. Then search for the Remote Desktop Connection in your search bar in your operating system.<br/>
+ A small Window with an input line opens. 
+ Please enter your Ethernet IP address there.
+ An identity question is displayed.
>[!Important]
>In your application, make sure that the settings for commissioning are sufficiently secure (security).
+ Please click Yes.
+ After that a login query will open.
+ Please enter your username and your password of your RevPi Connect 4.
+ Now the graphical desktop opens directly.
+ If you want to use the Python program you need a different display number.
+ You can find this number in a file called "xrdp-sesman.log". 
```
sudo nano /var/log/xrdp-sesman.log
```
+ Exit this file with ctrl + X.
+ Change the DISPLAY number:
```
export DISPLAY=:10.0
```
+ Control the change with:
```
echo $DISPLAY
```
+ Start the Python script with: 
```
sudo -E python3 PILZ_Sample_Counting_Mate.py
```

## 12. License Information

>[!Note]
>This documentation is licensed under the CC-BY-ND-4.0.txt- see the license file for details. Here you can find a short description about the license &#128279;(https://creativecommons.org/licenses/by-nd/4.0/).
>Furthermore, the code snippets, example Python programs and the "Installation_and_Configuration_Script.sh" are subject to the license CC0-1.0.txt- see the license file for details. Here you can find a short description about the license &#128279;(https://creativecommons.org/publicdomain/zero/1.0/).

Copyright (c) 2025 Pilz GmbH & Co. KG<br/>