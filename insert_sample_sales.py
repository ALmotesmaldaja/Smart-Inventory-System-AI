import pandas as pd
import os
from database.db_connection import create_connection

def insert_sales_from_file(file_path):
    # 🧩 Check file existence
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

    query = "INSERT INTO sales (product_id, quantity_sold, sale_date) VALUES (%s, %s, %s)"

    try:
        cursor.executemany(query, sales_data.values.tolist())
        connection.commit()
        print(f"✅ Successfully inserted {len(sales_data)} sales records from '{file_path}'!")
    except Exception as e:
        print(f"❌ Error inserting data: {e}")
        connection.rollback()
    finally:
        cursor.close()
        connection.close()

if __name__ == "__main__":
    # 🧩 You can change this to your desired file name
    insert_sales_from_file("sales_data.csv")
