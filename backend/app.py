from flask import Flask, jsonify, request
from flask_cors import CORS
import pymysql
import threading
from backend.network.http_apk_detector import start_http_monitor
from core.log_collector import read_logs
from detection.pattern_detector import detect_patterns
from detection.anomaly_detector import detect_anomalies
from core.alert_manager import save_alert

# ===============================
# APP CONFIG
# ===============================
app = Flask(__name__, static_folder="../frontend", static_url_path="")
CORS(app)
threading.Thread(target=start_http_monitor, daemon=True).start()

# ===============================
# LOGIN PAGE
# ===============================
@app.route("/")
def landing():
    return app.send_static_file("landing.html")


@app.route("/login.html")
def login_html():
    return app.send_static_file("login.html")


@app.route("/index.html")
def dashboard():
    return app.send_static_file("index.html")


@app.route("/analytics.html")
def analytics():
    return app.send_static_file("analytics.html")


# ===============================
# LOGIN API
# ===============================
# ===============================
# LOGIN API (FIXED)
# ===============================
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()   # ✅ FIX

    username = data.get("username")
    password = data.get("password")

    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="likitha@1423",
        database="cyber_sentinel"
    )

    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE username=%s AND password=%s",
        (username, password)
    )

    result = cur.fetchone()
    conn.close()

    return jsonify({"success": result is not None})

# ===============================
# LOG BASED DETECTION
# ===============================
@app.route("/run-detection")
def run_detection():

    logs = read_logs("logs/system.log") + read_logs("logs/network.log")

    patterns = detect_patterns(logs)
    anomalies = detect_anomalies(logs)

    for log, sev, risk in patterns:
        save_alert("Pattern", sev, risk, "Logs", log)

    for log, sev, risk in anomalies:
        save_alert("Anomaly", sev, risk, "ML", log)

    return jsonify({"status": "Detection Completed"})


# ===============================
# ALERTS API
# ===============================
@app.route("/alerts")
def alerts():

    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="likitha@1423",
        database="cyber_sentinel"
    )

    cur = conn.cursor(pymysql.cursors.DictCursor)

    cur.execute("SELECT * FROM alerts ORDER BY timestamp DESC")

    data = cur.fetchall()

    conn.close()

    return jsonify(data)


# ===============================
# AGENT DATA (SYSTEM + DPI)
# ===============================
@app.route("/agent-data", methods=["POST"])
def agent_data():

    data = request.json

    cpu = data.get("cpu")
    files = data.get("file_count")
    connections = data.get("connections")
    suspicious_files = data.get("suspicious_files", [])
    packet_alerts = data.get("packet_alerts", [])

    # CPU ALERT
    if cpu is not None and cpu > 80:
        save_alert(
            "System",
            "High",
            90,
            "CPU",
            f"High CPU usage detected: {cpu}%"
        )

    # FILE ALERT
    if files is not None and files > 1500:
        save_alert(
            "System",
            "Medium",
            60,
            "Files",
            f"High number of user files detected: {files}"
        )

    # NETWORK ALERT
    if connections is not None and connections > 100:
        save_alert(
            "Network",
            "High",
            85,
            "Network",
            f"Too many active network connections: {connections}"
        )

    # SUSPICIOUS FILE ALERT
    if suspicious_files:
        save_alert(
            "FileSystem",
            "High",
            85,
            "Files",
            f"Suspicious executable files detected: {len(suspicious_files)}"
        )

    # DPI ALERTS
    for alert in packet_alerts:

        alert_type = alert.get("type", "Insecure APK Download")
        severity = alert.get("severity", "High")
        risk = alert.get("risk_score", 90)
        src = alert.get("src", "Unknown")

        save_alert(
            alert_type,
            severity,
            risk,
            "DPI",
            f"{alert_type} detected from {src}"
        )

    return jsonify({"status": "Agent data processed"})


# ===============================
# TEST ROUTE (FOR APK ALERT)
# ===============================
@app.route("/test-apk-alert")
def test_apk_alert():

    save_alert(
        "Insecure APK Download",
        "High",
        90,
        "DPI",
        "HTTP APK download detected from 127.0.0.1"
    )

    return jsonify({"status": "APK test alert inserted"})


# ===============================
# RUN SERVER
# ===============================
if __name__ == "__main__":
    app.run(debug=True)