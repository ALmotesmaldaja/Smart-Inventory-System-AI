import pandas as pd
import os
from database.db_connection import create_connection

def insert_sales_from_file(file_path):
    # 🧩 Check if the file exists
    if not os.path.exists(file_path):
        print(f"❌ Error: File '{file_path}' not found.")
        return

    # 🧩 Determine file type (CSV or Excel)
    file_ext = os.path.splitext(file_path)[1].lower()

    try:
        if file_ext == ".csv":
            sales_data = pd.read_csv(file_path)
        elif file_ext in [".xls", ".xlsx"]:
            sales_data = pd.read_excel(file_path)
        else:
            print("❌ Error: Unsupported file type. Please use CSV or Excel.")
            return
    except Exception as e:
        print(f"❌ Error reading file: {e}")
        return

    # 🧩 Validate required columns
    required_columns = {'product_id', 'quantity_sold', 'sale_date'}
    if not required_columns.issubset(sales_data.columns):
        print("❌ Error: Missing one or more required columns (product_id, quantity_sold, sale_date).")
        return

    # 🧩 Connect to MySQL
    connection = create_connection()
    cursor = connection.cursor()

    inserted_count = 0
    skipped_count = 0

    for _, row in sales_data.iterrows():
        product_id = int(row['product_id'])
        quantity_sold = int(row['quantity_sold'])
        sale_date = str(row['sale_date'])

        # 🔍 Check if this record already exists
        cursor.execute(
            "SELECT COUNT(*) FROM sales WHERE product_id = %s AND sale_date = %s",
            (product_id, sale_date)
        )
        exists = cursor.fetchone()[0]

        if exists:
            skipped_count += 1
            continue  # Skip duplicates

        # 🧩 Insert new record
        try:
            cursor.execute(
                "INSERT INTO sales (product_id, quantity_sold, sale_date) VALUES (%s, %s, %s)",
                (product_id, quantity_sold, sale_date)
            )
            inserted_count += 1
        except Exception as e:
            print(f"⚠️ Skipping record due to error: {e}")

    # 🧩 Commit changes
    connection.commit()
    cursor.close()
    connection.close()

    print(f"✅ Inserted {inserted_count} new sales record(s).")
    print(f"🔁 Skipped {skipped_count} duplicate record(s).")

if __name__ == "__main__":
    # 🧩 You can replace this filename if needed
    insert_sales_from_file("sales_data.csv")
