import mysql.connector

def create_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Root@1234",  # غيّرها لكلمة المرور اللي استخدمتها
            database="smart_inventory"
        )
        if connection.is_connected():
            print("✅ Connected to MySQL Database successfully!")
        return connection
    except mysql.connector.Error as e:
        print("❌ Error while connecting to MySQL:", e)
        return None

