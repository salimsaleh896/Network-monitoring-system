import mysql.connector
import time
import requests
from scapy.all import ARP, Ether, srp
from mac_vendor_lookup import MacLookup
from pythonping import ping

# Pre-load vendor database
vendor_tool = MacLookup()
try:
    vendor_tool.update_vendors()
except:
    print("⚠️ Using local vendor cache.")

db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'network_monitor',
    'port': 3305
}

last_status_cache = {}


def get_latency(ip):
    try:
        response_list = ping(ip, count=2, timeout=1)
        return round(response_list.rtt_avg_ms, 2) if response_list.success() else None
    except:
        return None


def scan_network(ip_range):
    print(f"🔍 Scanning {ip_range}...")
    arp = ARP(pdst=ip_range)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    result = srp(ether/arp, timeout=3, verbose=False)[0]

    devices = []
    for sent, received in result:
        mac = received.hwsrc
        ip = received.psrc
        try:
            vendor = vendor_tool.lookup(mac)
        except:
            vendor = "Unknown Device"
        devices.append({'ip': ip, 'mac': mac, 'vendor': vendor})
    return devices


def save_data(found_devices):
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        for d in found_devices:
            cursor.execute("""
                INSERT INTO devices (ip_address, mac_address, vendor)
                VALUES (%s, %s, %s)
                ON DUPLICATE KEY UPDATE ip_address = VALUES(ip_address), vendor = VALUES(vendor)
            """, (d['ip'], d['mac'], d['vendor']))

            cursor.execute(
                "SELECT id FROM devices WHERE mac_address = %s", (d['mac'],))
            device_id = cursor.fetchone()[0]

            latency = get_latency(d['ip'])
            status = "UP" if latency is not None else "DOWN"

            cursor.execute("""
                INSERT INTO network_logs (device_id, status, latency_ms)
                VALUES (%s, %s, %s)
            """, (device_id, status, latency if latency else 0.0))

        conn.commit()
        conn.close()
        print(f"✅ Sync complete at {time.strftime('%H:%M:%S')}")
    except Exception as e:
        print(f"❌ DB Error: {e}")


if __name__ == "__main__":
    # TARGET NETWORK MUST MATCH DASHBOARD
    my_range = "192.168.2.0/24"
    while True:
        found = scan_network(my_range)
        save_data(found)
        time.sleep(30)
