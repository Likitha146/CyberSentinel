from database.db_config import get_connection

def save_alert(alert_type, severity, risk, source, desc):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO alerts (alert_type, severity, risk_score, source, description)
        VALUES (%s, %s, %s, %s, %s)
    """, (alert_type, severity, risk, source, desc))

    conn.commit()
    conn.close()