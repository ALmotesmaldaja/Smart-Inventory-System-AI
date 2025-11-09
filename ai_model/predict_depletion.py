import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pandas as pd
from sklearn.linear_model import LinearRegression
from database.db_connection import create_connection
from datetime import datetime

def predict_depletion_days():
    connection = create_connection()

    # 🔹 Fetch historical sales and current stock data
    sales_query = """
        SELECT s.product_id, p.name, s.sale_date, s.quantity_sold, p.quantity AS current_stock
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        ORDER BY s.product_id, s.sale_date;
    """
    sales_data = pd.read_sql(sales_query, connection)
    connection.close()

    # 🔹 Store predictions for each product
    predictions = []

    for product_id, group in sales_data.groupby('product_id'):
        if len(group) < 3:
            continue  # Not enough data for a reliable forecast

        # 🔹 Prepare data for linear regression
        group = group.reset_index(drop=True)
        group['day_num'] = range(1, len(group) + 1)

        X = group[['day_num']]
        y = group['quantity_sold']

        model = LinearRegression()
        model.fit(X, y)

        # 🔹 Predict next day's average sales
        avg_sales = model.predict([[len(group) + 1]])[0]
        if avg_sales <= 0:
            continue  # Product is no longer selling

        current_stock = group['current_stock'].iloc[-1]
        days_left = current_stock / avg_sales

        predictions.append({
            'product': group['name'].iloc[0],
            'current_stock': current_stock,
            'daily_sales_est': round(avg_sales, 2),
            'days_until_out': int(round(days_left))  # whole number
        })

    print("\n📊 AI Forecast: Predicted Days Until Stock Depletion\n")
    if not predictions:
        print("⚠️ Insufficient historical data available to generate reliable predictions.")
        return

    results_df = pd.DataFrame(predictions)
    print(results_df.to_string(index=False))

    # 🔹 Add explanation
    print("\n⚙️ Note: 'Days Until Out' represents the estimated number of *whole days* remaining before each product runs out of stock.\n")

    # ================================
    # 🔹 Save results to ai_forecast table
    # ================================
    connection = create_connection()
    cursor = connection.raw_connection().cursor()

    # Empty the table before inserting new predictions (optional)
    cursor.execute("DELETE FROM ai_forecast")

    insert_query = """
        INSERT INTO ai_forecast (product_name, current_stock, daily_sales_est, days_until_out, forecast_date)
        VALUES (%s, %s, %s, %s, %s)
    """

    today = datetime.now().date()

    for _, row in results_df.iterrows():
        cursor.execute(insert_query, (
            row['product'],
            row['current_stock'],
            row['daily_sales_est'],
            row['days_until_out'],
            today
        ))

    connection.raw_connection().commit()
    connection.dispose()

    print("✅ Forecast results have been saved successfully to the 'ai_forecast' table.")

if __name__ == "__main__":
    predict_depletion_days()
