import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pandas as pd
from sklearn.linear_model import LinearRegression
from database.db_connection import create_connection
from datetime import datetime

def predict_depletion_days():
    connection = create_connection()

    # 🔹 Retrieve sales data from the database
    sales_query = """
        SELECT s.product_id, p.name, s.sale_date, s.quantity_sold, p.quantity AS current_stock
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        ORDER BY s.product_id, s.sale_date;
    """
    sales_data = pd.read_sql(sales_query, connection)
    connection.close()

    # 🔹 List to store prediction results for each product
    predictions = []

    for product_id, group in sales_data.groupby('product_id'):
        # Skip products with insufficient historical data for prediction
        if len(group) < 3:
            continue  

        # 🔹 Prepare the data for machine learning analysis
        group = group.reset_index(drop=True)
        group['day_num'] = range(1, len(group) + 1)

        X = group[['day_num']]
        y = group['quantity_sold']

        model = LinearRegression()
        model.fit(X, y)

        # 🔹 Estimate the daily sales trend using linear regression
        avg_sales = model.predict([[len(group) + 1]])[0]

        # Skip products that show no positive sales trend
        if avg_sales <= 0:
            continue  

        current_stock = group['current_stock'].iloc[-1]
        days_left = current_stock / avg_sales

        predictions.append({
            'product': group['name'].iloc[0],
            'current_stock': current_stock,
            'daily_sales_est': round(avg_sales, 2),
            'days_until_out': round(days_left, 1)
        })

    # 🔹 Display the final AI-generated stock depletion forecast
    print("\n📊 AI Forecast: Predicted Days Until Stock Depletion\n")
    if not predictions:
        print("Insufficient historical data available to generate reliable predictions.")
        return

    results_df = pd.DataFrame(predictions)
    print(results_df.to_string(index=False))

if __name__ == "__main__":
    predict_depletion_days()
