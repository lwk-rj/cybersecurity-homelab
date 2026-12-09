* **Monitored Endpoint:** Ubuntu Server (`ubuntu-target`) at `192.168.56.102` running the Wazuh Agent and OpenSSH

## Project 1: Mini SOC (Wazuh SIEM)
* Deployed the Wazuh OVA and configured dual-interface networking to isolate lab telemetry from the host network.
* Provisioned an Ubuntu Server VM, installed OpenSSH, and enrolled it as an active Wazuh agent.
* Simulated failed SSH login attempts from the host machine and verified real-time alert generation and log ingestion in the Wazuh dashboard.

## Project 2: Python Security Tools

### 1. TCP Port Scanner & Banner Grabber (`port_scanner.py`)
* Scans a target IP across a defined port range using Python's `socket` library.
* Identifies open ports (e.g., Port 22/SSH) and grabs service banners to identify running versions.

### 2. SSH Log Parser (`log_parser.py`)
* Parses `/var/log/auth.log` using regular expressions (`re`) to extract source IPs from failed login attempts.
* Aggregates counts per IP and flags potential brute-force activity exceeding a configurable threshold.

### 3. File Integrity Monitor (`fim.py`)
* Generates a SHA-256 hash baseline (`baseline.json`) for all files in a monitored directory.
* Detects and alerts on newly added, modified, or deleted files during subsequent integrity checks.

## What I Learned
* Configuring isolated VirtualBox Host-Only networks and managing Linux servers over SSH.
* Enrolling endpoints into a SIEM and tracing simulated attacks from raw Linux logs (`/var/log/auth.log`) to dashboard alerts.
* Writing foundational defensive and reconnaissance scripts in Python without external dependencies.
