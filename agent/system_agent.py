import psutil
import os
import requests
from scapy.all import sniff, IP, Raw

# =========================
# BACKEND CONFIG
# =========================
BACKEND_URL = "http://127.0.0.1:5000/agent-data"

# =========================
# CPU MONITORING
# =========================
def read_cpu():
    return psutil.cpu_percent(interval=1)

# =========================
# BASIC FILE COUNT SCAN
# =========================
def scan_user_files():
    path = os.path.expanduser("~")
    count = 0

    for root, dirs, files in os.walk(path):
        count += len(files)
        if count > 2000:
            break

    return count

# =========================
# DETAILED FILE SCAN
# =========================
SUSPICIOUS_EXTENSIONS = [".exe", ".bat", ".ps1", ".sh"]

def scan_user_files_detailed():
    user_path = os.path.expanduser("~")
    suspicious_files = []

    for root, dirs, files in os.walk(user_path):
        for f in files:
            if any(f.lower().endswith(ext) for ext in SUSPICIOUS_EXTENSIONS):
                suspicious_files.append(os.path.join(root, f))

        if len(suspicious_files) > 20:
            break

    return suspicious_files

# =========================
# NETWORK ACTIVITY
# =========================
def network_activity():
    return len(psutil.net_connections())

# =========================
# DPI KEYWORDS
# =========================
SUSPICIOUS_KEYWORDS = [
    b"password",
    b"login",
    b"admin",
    b"cmd.exe",
    b"/bin/sh"
]

# =========================
# SEND ALERT TO BACKEND
# =========================
def send_packet_alert(alert):
    try:
        requests.post(BACKEND_URL, json={"packet_alerts": [alert]})
        print("🚨 Alert sent to backend")
    except Exception as e:
        print("❌ Failed to send alert:", e)

# =========================
# PACKET HANDLER
# =========================
def packet_handler(packet):
    print("Packet received")

    if packet.haslayer(IP) and packet.haslayer(Raw):

        payload = packet[Raw].load
        payload_lower = payload.lower()

        # Debug view
        print(payload_lower[:120])

        # -------------------------
        # 1️⃣ Keyword Detection
        # -------------------------
        for keyword in SUSPICIOUS_KEYWORDS:
            if keyword in payload_lower:

                print("⚠ Suspicious keyword detected")

                alert = {
                    "type": "Keyword Detected",
                    "src": packet[IP].src,
                    "dst": packet[IP].dst,
                    "severity": "Medium",
                    "risk_score": 60
                }

                send_packet_alert(alert)
                return

        # -------------------------
        # 2️⃣ APK Download Detection
        # -------------------------
        if b"get" in payload_lower and b".apk" in payload_lower:

            print("🔥 APK DOWNLOAD DETECTED")

            alert = {
                "type": "Insecure APK Download",
                "src": packet[IP].src,
                "dst": packet[IP].dst,
                "severity": "High",
                "risk_score": 90
            }

            send_packet_alert(alert)

# =========================
# START PACKET SNIFFING
# =========================
def start_packet_monitoring():
    print("🔎 Listening for packets...")
    sniff(prn=packet_handler, store=False)

# =========================
# MAIN EXECUTION
# =========================
if __name__ == "__main__":

    print("🔍 Running Cyber Sentinel Advanced System Agent...\n")

    cpu = read_cpu()
    files = scan_user_files()
    connections = network_activity()
    suspicious = scan_user_files_detailed()

    data = {
        "cpu": cpu,
        "file_count": files,
        "connections": connections,
        "suspicious_files": suspicious[:10],
        "packet_alerts": []
    }

    try:
        requests.post(BACKEND_URL, json=data)
        print("✅ System metrics sent to backend")
    except Exception as e:
        print("❌ Backend not reachable:", e)

    start_packet_monitoring()

    def detect_apk_download():
     print("🔎 Monitoring for APK downloads...")

    while True:
        connections = psutil.net_connections(kind='inet')

        for conn in connections:
            if conn.raddr and conn.raddr.port == 8000:

                alert = {
                    "type": "Insecure APK Download",
                    "src": str(conn.laddr.ip),
                    "dst": str(conn.raddr.ip),
                    "severity": "High",
                    "risk_score": 90
                }

                try:
                    requests.post(BACKEND_URL, json={"packet_alerts": [alert]})
                    print("🔥 APK DOWNLOAD DETECTED")
                    print("🚨 Alert sent to backend")

                except Exception as e:
                    print("❌ Failed to send alert:", e)

                