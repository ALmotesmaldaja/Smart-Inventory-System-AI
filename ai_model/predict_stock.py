import pandas as pd
from sklearn.linear_model import LinearRegression
from database.db_connection import create_connection

def predict_sales_trend():
    connection = create_connection()
    query = "SELECT sale_date, quantity_sold FROM sales ORDER BY sale_date;"
    data = pd.read_sql(query, connection)
    connection.close()

    data['day'] = range(1, len(data) + 1)
    X = data[['day']]
    y = data['quantity_sold']

    model = LinearRegression()
    model.fit(X, y)

    future = pd.DataFrame({'day': [len(data) + i for i in range(1, 8)]})
    predictions = model.predict(future)

    print("\n📈 AI Forecast: Projected Sales for the Upcoming Days\n")
    for i, pred in enumerate(predictions, start=1):
        print(f"Day {i}: {pred:.2f} units forecasted by the AI model")

if __name__ == "__main__":
    predict_sales_trend()
