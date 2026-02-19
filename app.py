from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'network_monitor',
    'port': 3305
}
# Replace your index() function with this updated version


@app.route('/')
def index():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)

        # 1. Latest device status
        cursor.execute("""
            SELECT d.ip_address, d.vendor, d.mac_address, l.status, l.latency_ms, l.timestamp
            FROM devices d
            JOIN network_logs l ON d.id = l.device_id
            WHERE l.id IN (SELECT MAX(id) FROM network_logs GROUP BY device_id)
            ORDER BY d.ip_address ASC
        """)
        devices = cursor.fetchall()

        # 2. History for the chart (Targets the Gateway IP from your image)
        cursor.execute("""
            SELECT l.latency_ms, l.timestamp
            FROM network_logs l
            JOIN devices d ON l.device_id = d.id
            WHERE d.ip_address = '192.168.2.1' 
            ORDER BY l.timestamp DESC LIMIT 20
        """)
        history = cursor.fetchall()
        history.reverse()

        conn.close()

        # We pre-format the chart data to avoid JavaScript errors
        chart_labels = [h['timestamp'].strftime('%H:%M:%S') for h in history]
        chart_values = [float(h['latency_ms']) for h in history]

        return render_template('index.html',
                               devices=devices,
                               labels=chart_labels,
                               values=chart_values)
    except Exception as e:
        print(f"❌ DB Error: {e}")
        return f"Database Error: {e}"


if __name__ == '__main__':
    app.run(debug=True)
