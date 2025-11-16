import random
import datetime
import mysql.connector

# ---------------------- CONFIG ----------------------
DB_USER = "root"
DB_PASS = "Root@2025"
DB_NAME = "smart_inventory"
DB_HOST = "localhost"

# Products configuration: min/max daily sales range
PRODUCTS = {
    1: {"name": "Milk", "min": 3, "max": 10},
    2: {"name": "Bread", "min": 5, "max": 15},
    3: {"name": "Eggs", "min": 2, "max": 8},
    4: {"name": "Rice", "min": 1, "max": 4},
    5: {"name": "Pepsi", "min": 4, "max": 12},
    6: {"name": "Chips", "min": 2, "max": 9},
}

DAYS = 90  # Number of days to generate data for
# ----------------------------------------------------

def create_connection():
    """Create MySQL database connection."""
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASS,
            database=DB_NAME
        )
        print("✅ Connected to MySQL successfully!")
        return conn
    except Exception as e:
        print(f"❌ Failed to connect to database: {e}")
        return None

def generate_data():
    """Generate synthetic sales data for AI training."""
    conn = create_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    # OPTIONAL: clean old sales data
    cursor.execute("DELETE FROM sales")
    conn.commit()

    start_date = datetime.date(2025, 1, 1)

    print("\n🟦 Generating synthetic sales data...\n")

    for product_id, info in PRODUCTS.items():
        print(f"➡ Generating for product: {info['name']}")

        for i in range(DAYS):
            sale_date = start_date + datetime.timedelta(days=i)
            quantity_sold = random.randint(info["min"], info["max"])

            cursor.execute("""
                INSERT INTO sales (product_id, quantity_sold, sale_date)
                VALUES (%s, %s, %s)
            """, (product_id, quantity_sold, sale_date))

        print(f"   ✔ Done generating for {info['name']}")

    conn.commit()
    conn.close()

    print("\n🎉 Successfully generated 90-day sales dataset!")
    print("📌 You can now run AI prediction again.")

if __name__ == "__main__":
    generate_data()
