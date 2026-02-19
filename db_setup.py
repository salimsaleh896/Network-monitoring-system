import mysql.connector

# Database connection configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',  # Empty string as seen in your phpMyAdmin
    'database': 'network_monitor',
    'port': 3305     # CRITICAL: Your XAMPP is using 3305
}


def create_tables():
    try:
        # Connect to MySQL
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        print("Connected to MySQL successfully!")

        # 1. Create the 'devices' table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS devices (
                id INT AUTO_INCREMENT PRIMARY KEY,
                ip_address VARCHAR(15) NOT NULL,
                mac_address VARCHAR(17) NOT NULL,
                vendor VARCHAR(100),
                device_name VARCHAR(100) DEFAULT 'Unknown',
                UNIQUE KEY unique_mac (mac_address)
            )
        """)
        print("Table 'devices' is ready.")

        # 2. Create the 'network_logs' table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS network_logs (
                id INT AUTO_INCREMENT PRIMARY KEY,
                device_id INT,
                status VARCHAR(10) NOT NULL,
                latency_ms FLOAT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (device_id) REFERENCES devices(id)
            )
        """)
        print("Table 'network_logs' is ready.")

        conn.close()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    create_tables()
