from database.db_connection import create_connection

# دالة لإضافة منتج جديد
def add_product(name, category, quantity, price, expiry_date):
    connection = create_connection()
    if connection:
        try:
            cursor = connection.cursor()
            query = """
            INSERT INTO products (name, category, quantity, price, expiry_date)
            VALUES (%s, %s, %s, %s, %s)
            """
            data = (name, category, quantity, price, expiry_date)
            cursor.execute(query, data)
            connection.commit()
            print(f"✅ Product '{name}' added successfully!")
        except Exception as e:
            print("❌ Error adding product:", e)
        finally:
            cursor.close()
            connection.close()

# دالة لعرض جميع المنتجات
def show_products():
    connection = create_connection()
    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM products")
            rows = cursor.fetchall()
            print("\n📦 Current Products in Inventory:")
            for row in rows:
                print(row)
        except Exception as e:
            print("❌ Error reading products:", e)
        finally:
            cursor.close()
            connection.close()

