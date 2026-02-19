# 🛰️ SmartNetwork Monitor
A real-time network discovery and performance monitoring dashboard built with Python (Flask), Scapy, and MySQL.

## 🚀 Features
* **Live Network Scanning**: Automatically discovers devices using ARP requests.
* **Vendor Identification**: Resolves MAC addresses to manufacturers (e.g., TP-Link, Tenda).
* **Latency Tracking**: Monitors gateway response times using ICMP pings.
* **Visual Dashboard**: Interactive line charts powered by Chart.js.
* **Status History**: Logs device uptime and downtime in a MySQL database.

## 🛠️ Tech Stack
* **Backend**: Python 3.x, Flask
* **Database**: MySQL / MariaDB
* **Frontend**: Bootstrap 5, Chart.js
* **Networking**: Scapy, Pythonping

## 📋 Prerequisites
* Python 3.8+
* MySQL Server (XAMPP or standalone)
* **Administrator/Root Privileges** (Required for Scapy to perform ARP scans)

## 🔧 Setup Instructions
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/salimsaleh896/smartnetwork-monitor.git](https://github.com/salimsaleh896/smartnetwork-monitor.git)
   cd smartnetwork-monitor