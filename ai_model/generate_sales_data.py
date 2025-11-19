import random
import datetime
import mysql.connector

# ---------------------- CONFIG ----------------------
DB_USER = "root"
DB_PASS = "Root@1234"   # ← حسب كلمة مرورك
DB_NAME = "smart_inventory"
DB_HOST = "localhost"

# المنتجات
PRODUCTS = {
    1: {"name": "Milk", "min": 3, "max": 10},
    2: {"name": "Bread", "min": 5, "max": 15},
    3: {"name": "Eggs", "min": 2, "max": 8},
    4: {"name": "Rice", "min": 1, "max": 4},
    5: {"name": "Pepsi", "min": 4, "max": 12},
    6: {"name": "Chips", "min": 2, "max": 9},
}

DAYS = 180  # ← 180 يوم
# ----------------------------------------------------

def create_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASS,
        database=DB_NAME
    )

def generate_data():
    conn = create_connection()
    cursor = conn.cursor()

    start_date = datetime.date(2025, 1, 1)

    print("🟦 Generating synthetic sales data for 180 days...\n")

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

    print("\n🎉 Successfully generated 180-day sales dataset!")
    print("📌 You can now run AI prediction and evaluation again.")

if __name__ == "__main__":
    generate_data()
