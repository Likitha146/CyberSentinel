# 🔐 Cyber Sentinel – Intrusion Detection System

Cyber Sentinel is a **Hybrid Intrusion Detection System (IDS)** that monitors system logs and network traffic to detect suspicious activities in real time.

It combines:
- Log-based detection
- Pattern & anomaly detection
- Network packet inspection (DPI)
- Insecure APK download detection over HTTP

---

# 🚀 Features

- 📊 Real-time Alerts Dashboard  
- ⚠️ Pattern-based Detection (rule-based threats)  
- 🤖 Anomaly Detection (behavior-based threats)  
- 🌐 HTTP Packet Monitoring using Scapy  
- 📦 Detects insecure APK downloads over HTTP  
- 🔥 Severity & Risk Scoring System  
- 🗄 Alerts stored in MySQL database  
- 📈 Analytics Dashboard with charts  

---

# 🛠 Tech Stack

- Python  
- Flask  
- MySQL  
- Scapy (Packet Sniffing)  
- HTML, CSS, JavaScript  
- Chart.js  

---

# 📁 Project Structure
CyberSentinel/
│
├── backend/
│ ├── app.py # Main Flask server
│ ├── network/
│ │ └── http_apk_detector.py # Packet sniffing + APK detection
│ │
│ ├── core/
│ │ ├── log_collector.py # Reads system & network logs
│ │ └── alert_manager.py # Saves alerts to database
│ │
│ ├── detection/
│ │ ├── pattern_detector.py # Rule-based detection
│ │ └── anomaly_detector.py # ML-based anomaly detection
│ │
│ ├── database/
│ │ ├── db_config.py # DB connection setup
│ │ └── db_init.sql # Database schema
│
├── frontend/
│ ├── login.html
│ ├── index.html
│ ├── analytics.html
│ ├── script.js # Frontend logic
│ └── style.css
│
├── logs/
│ ├── system.log
│ └── network.log
│
├── requirements.txt
└── README.md


---

# ⚙️ How It Works

### 🔍 1. Log Monitoring
- Reads system and network logs
- Detects suspicious patterns

### 🤖 2. Detection Engine
- Pattern Detection → known threats
- Anomaly Detection → unusual behavior

### 🌐 3. Network Monitoring
- Uses Scapy to sniff HTTP traffic
- Detects `.apk` downloads over HTTP

### 🚨 4. Alert System
- Generates alerts with:
  - Type
  - Severity
  - Risk score
  - Timestamp

### 📊 5. Dashboard
- Displays alerts in real-time
- Shows analytics and trends

---

# ▶️ How to Run the Project

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Cyber-Sentinel.git

cd Cyber-Sentinel

2️⃣ Create Virtual Environment
python -m venv venv

Activate:

Windows:venv\Scripts\activate

Mac/Linux:source venv/bin/activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Install Npcap (IMPORTANT for packet sniffing)

Download from:
👉 https://npcap.com

5️⃣ Setup Database (MySQL)

Run:

CREATE DATABASE cyber_sentinel;

Then run:database/db_init.sql

6️⃣ Run the Server
python -m backend.app

7️⃣ Open in Browser
http://127.0.0.1:5000/login.html

🔐 Default Login
Username: admin  
Password: admin123

🧪 Testing APK Detection

Run:curl http://example.com/test.apk

If detected:

[ALERT] APK Download Detected!

⚠️ Limitations
Works only for HTTP (not HTTPS)
Requires admin privileges for packet sniffing
Depends on system network traffic

🚀 Future Improvements
Auto-block malicious IPs
Threat intelligence integration (VirusTotal)
Email alert system
Advanced ML models
Real-time socket updates