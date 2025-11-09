import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pandas as pd
from sklearn.linear_model import LinearRegression
from database.db_connection import create_connection
from datetime import datetime

def predict_depletion_days():
    connection = create_connection()

    sales_query = """
        SELECT s.product_id, p.name, s.sale_date, s.quantity_sold, p.quantity AS current_stock
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        ORDER BY s.product_id, s.sale_date;
    """
    sales_data = pd.read_sql(sales_query, con=connection)
    predictions = []

    for product_id, group in sales_data.groupby('product_id'):
        if len(group) < 3:
            continue

        group = group.reset_index(drop=True)
        group['day_num'] = range(1, len(group) + 1)

        X = group[['day_num']]
        y = group['quantity_sold']

        model = LinearRegression()
        model.fit(X, y)

        avg_sales = model.predict([[len(group) + 1]])[0]
        if avg_sales <= 0:
            continue

        current_stock = group['current_stock'].iloc[-1]
        days_left = current_stock / avg_sales

        predictions.append({
            'product': group['name'].iloc[0],
            'current_stock': int(current_stock),
            'daily_sales_est': round(float(avg_sales), 2),
            'days_until_out': round(float(days_left), 1)
        })

    print("\n📊 AI Forecast: Predicted Days Until Stock Depletion\n")
    if not predictions:
        print("Insufficient historical data available to generate reliable predictions.")
        return

    # 🟢 حذف البيانات القديمة من الجدول (اختياري)
    with connection.cursor() as cursor:
        cursor.execute("DELETE FROM ai_forecast")

    # 🟢 إدخال النتائج الجديدة إلى قاعدة البيانات
    insert_query = """
        INSERT INTO ai_forecast (product_name, current_stock, daily_sales_est, days_until_out, forecast_date)
        VALUES (%s, %s, %s, %s, %s)
    """
    current_date = datetime.now().date()
    with connection.cursor() as cursor:
        for pred in predictions:
            cursor.execute(insert_query, (
                pred['product'],
                pred['current_stock'],
                pred['daily_sales_est'],
                pred['days_until_out'],
                current_date
            ))
        connection.commit()

    # 🟢 عرض النتائج على الشاشة أيضًا
    results_df = pd.DataFrame(predictions)
    print(results_df.to_string(index=False))

    connection.close()
    print("\n✅ Forecast results saved successfully to 'ai_forecast' table.")

if __name__ == "__main__":
    predict_depletion_days()
