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
# دالة لتسجيل عملية بيع وتحديث الكمية في المخزون
def sell_product(product_id, quantity_sold):
    connection = create_connection()
    if connection:
        try:
            cursor = connection.cursor()

            # 1️⃣ تحقق من الكمية المتوفرة
            cursor.execute("SELECT quantity FROM products WHERE product_id = %s", (product_id,))
            result = cursor.fetchone()

            if not result:
                print(f"❌ Product with ID {product_id} not found.")
                return

            current_quantity = result[0]
            if quantity_sold > current_quantity:
                print(f"⚠️ Not enough stock! Only {current_quantity} items available.")
                return

            # 2️⃣ حدّث الكمية في جدول المنتجات
            new_quantity = current_quantity - quantity_sold
            cursor.execute("UPDATE products SET quantity = %s WHERE product_id = %s", (new_quantity, product_id))

            # 3️⃣ أضف العملية إلى جدول المبيعات
            cursor.execute(
                "INSERT INTO sales (product_id, quantity_sold, sale_date) VALUES (%s, %s, NOW())",
                (product_id, quantity_sold)
            )

            connection.commit()
            print(f"🛒 Sold {quantity_sold} unit(s) of product ID {product_id}. Remaining: {new_quantity}")
        except Exception as e:
            print("❌ Error during sale:", e)
        finally:
            cursor.close()
            connection.close()

