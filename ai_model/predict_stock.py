import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error
from database.db_connection import get_sqlalchemy_engine


def best_model_for_sales(y, X):
    """Returns best model between: Moving Average, Linear Regression, RandomForest"""

    n = len(y)
    if n < 15:
        return None, None  # Not enough data

    split_idx = int(n * 0.8)

    X_train, y_train = X[:split_idx], y[:split_idx]
    X_test, y_test = X[split_idx:], y[split_idx:]

    results = {}

    # 1) Moving Average (7-day)
    preds_ma = []
    for idx in range(split_idx, n):
        window = y[max(0, idx - 7):idx]
        preds_ma.append(np.mean(window))

    rmse_ma = np.sqrt(mean_squared_error(y_test, preds_ma))
    mape_ma = mean_absolute_percentage_error(y_test, preds_ma)
    results["MovingAverage7"] = (rmse_ma, mape_ma, None)

    # 2) Linear Regression
    lr = LinearRegression()
    lr.fit(X_train, y_train)
    preds_lr = lr.predict(X_test)
    rmse_lr = np.sqrt(mean_squared_error(y_test, preds_lr))
    mape_lr = mean_absolute_percentage_error(y_test, preds_lr)
    results["LinearRegression"] = (rmse_lr, mape_lr, lr)

    # 3) Random Forest
    rf = RandomForestRegressor(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)
    preds_rf = rf.predict(X_test)
    rmse_rf = np.sqrt(mean_squared_error(y_test, preds_rf))
    mape_rf = mean_absolute_percentage_error(y_test, preds_rf)
    results["RandomForest"] = (rmse_rf, mape_rf, rf)

    # Pick best model by lowest MAPE
    best_name = min(results, key=lambda k: results[k][1])
    rmse, mape, model = results[best_name]

    return best_name, model


def predict_sales_trend():
    engine = get_sqlalchemy_engine()
    if engine is None:
        print("❌ Could not connect to SQLAlchemy.")
        return

    query = "SELECT sale_date, quantity_sold FROM sales ORDER BY sale_date;"
    df = pd.read_sql(query, engine)

    if df.empty:
        print("⚠️ No sales data available.")
        return

    df["day"] = range(1, len(df) + 1)
    X = df["day"].values.reshape(-1, 1)
    y = df["quantity_sold"].values

    best_name, model = best_model_for_sales(y, X)

    if model is None and best_name == "MovingAverage7":
        # fallback to MA
        window = y[-7:] if len(y) >= 7 else y
        next_preds = [np.mean(window) for _ in range(7)]
    else:
        future_days = np.array([len(df) + i for i in range(1, 8)]).reshape(-1, 1)
        next_preds = model.predict(future_days)

    print("\n📈 AI Forecast: Sales Prediction for the Next 7 Days")
    print(f"🤖 Best Model Selected: {best_name}\n")

    for i, pred in enumerate(next_preds, start=1):
        print(f"Day {i}: {pred:.2f} units predicted")



if __name__ == "__main__":
    predict_sales_trend()
