import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pandas as pd
from sklearn.linear_model import LinearRegression
from database.db_connection import create_connection
from datetime import datetime

def predict_depletion_days():
    """AI-based prediction for the estimated number of days until each product runs out of stock."""

    try:
        connection = create_connection()
        print("✅ Connected to MySQL Database successfully via SQLAlchemy!")

        # 🔹 Fetch sales and product data
        sales_query = """
            SELECT s.product_id, p.name, s.sale_date, s.quantity_sold, p.quantity AS current_stock
            FROM sales s
            JOIN products p ON s.product_id = p.product_id
            ORDER BY s.product_id, s.sale_date;
        """
        sales_data = pd.read_sql(sales_query, connection)

        # 🔹 Store results for each product
        predictions = []

        for product_id, group in sales_data.groupby('product_id'):
            if len(group) < 3:
                continue  # Not enough data for prediction

            group = group.reset_index(drop=True)
            group['day_num'] = range(1, len(group) + 1)

            X = group[['day_num']]
            y = group['quantity_sold']

            model = LinearRegression()
            model.fit(X, y)

            avg_sales = model.predict([[len(group) + 1]])[0]

            if avg_sales <= 0:
                continue  # Product not selling anymore

            current_stock = group['current_stock'].iloc[-1]
            days_left = current_stock / avg_sales

            predictions.append({
                'product': group['name'].iloc[0],
                'current_stock': current_stock,
                'daily_sales_est': round(avg_sales, 2),
                'days_until_out': round(days_left, 0),  # Rounded to whole days
                'unit': 'days'
            })

        print("\n📊 AI Forecast: Predicted Days Until Stock Depletion\n")

        if not predictions:
            print("Insufficient historical data available to generate reliable predictions.")
            return

        results_df = pd.DataFrame(predictions)
        print(results_df.to_string(index=False))

    except Exception as e:
        print(f"❌ Error while connecting to MySQL: {e}")

    finally:
        if 'connection' in locals():
            connection.dispose()
            print("🔒 Database connection closed.")

if __name__ == "__main__":
    predict_depletion_days()
