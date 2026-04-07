from scapy.all import sniff, TCP, Raw
from core.alert_manager import save_alert
import datetime


def detect_http_apk(packet):
    try:
        if packet.haslayer(TCP) and packet.haslayer(Raw):

            tcp = packet[TCP]

            if tcp.dport == 80 or tcp.sport == 80:

                payload = packet[Raw].load.decode(errors="ignore")

                if "GET" in payload and ".apk" in payload.lower():

                    alert_data = {
                        "type": "Insecure APK Download",
                        "severity": "High",
                        "message": "APK downloaded over HTTP",
                        "timestamp": str(datetime.datetime.now())
                    }

                    print("[ALERT] APK Download Detected!")
                    save_alert(alert_data)

    except Exception as e:
        print("Error:", e)


def start_http_monitor():
    print("Monitoring HTTP traffic...")
    sniff(filter="tcp port 80", prn=detect_http_apk, store=False)