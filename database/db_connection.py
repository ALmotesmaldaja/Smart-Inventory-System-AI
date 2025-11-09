import mysql.connector

def create_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Root@2025",   # <-- كلمة السر الخاصة فيك
            database="smart_inventory"
        )
        if connection.is_connected():
            print("✅ Connected to MySQL Database successfully!")
            return connection
    except mysql.connector.Error as err:
        print(f"❌ Error while connecting to MySQL: {err}")
        return None
