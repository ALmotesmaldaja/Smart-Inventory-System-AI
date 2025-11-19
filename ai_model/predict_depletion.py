import numpy as np
import pandas as pd
from datetime import datetime
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error
from sqlalchemy import text
from database.db_connection import get_sqlalchemy_engine


def evaluate_models_for_product(y: np.ndarray, day_nums: np.ndarray):
    """
    Evaluate three forecasting approaches for a single product:
    1) 7-day Moving Average
    2) Linear Regression
    3) Random Forest Regressor

    Returns:
        best_model_name (str),
        best_next_day_pred (float),
        best_rmse (float),
        best_mape (float),
        best_accuracy (float)
    """
    n = len(y)
    if n < 15:
        # Too little data for a meaningful train/test split
        return None

    # 80% train, 20% test
    split_idx = int(n * 0.8)
    X_train = day_nums[:split_idx].reshape(-1, 1)
    y_train = y[:split_idx]
    X_test = day_nums[split_idx:].reshape(-1, 1)
    y_test = y[split_idx:]

    results = {}

    # 1) Moving Average (7 days)
    preds_ma = []
    for idx in range(split_idx, n):
        start = max(0, idx - 7)
        window = y[start:idx]
        if len(window) == 0:
            preds_ma.append(y[idx - 1])
        else:
            preds_ma.append(np.mean(window))

    rmse_ma = np.sqrt(mean_squared_error(y_test, preds_ma))
    mape_ma = mean_absolute_percentage_error(y_test, preds_ma)
    acc_ma = 1 - mape_ma
    results["MovingAverage7"] = {
        "rmse": rmse_ma,
        "mape": mape_ma,
        "accuracy": acc_ma
    }

    # 2) Linear Regression
    lr = LinearRegression()
    lr.fit(X_train, y_train)
    preds_lr = lr.predict(X_test)
    rmse_lr = np.sqrt(mean_squared_error(y_test, preds_lr))
    mape_lr = mean_absolute_percentage_error(y_test, preds_lr)
    acc_lr = 1 - mape_lr
    results["LinearRegression"] = {
        "rmse": rmse_lr,
        "mape": mape_lr,
        "accuracy": acc_lr,
        "model": lr
    }

    # 3) Random Forest Regressor
    rf = RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    )
    rf.fit(X_train, y_train)
    preds_rf = rf.predict(X_test)
    rmse_rf = np.sqrt(mean_squared_error(y_test, preds_rf))
    mape_rf = mean_absolute_percentage_error(y_test, preds_rf)
    acc_rf = 1 - mape_rf
    results["RandomForest"] = {
        "rmse": rmse_rf,
        "mape": mape_rf,
        "accuracy": acc_rf,
        "model": rf
    }

    # Pick best model by accuracy
    best_name = max(results.keys(), key=lambda k: results[k]["accuracy"])
    best_info = results[best_name]

    # Compute next-day prediction based on the best model
    next_day_num = n + 1

    if best_name == "MovingAverage7":
        # Use last 7 days as forecast basis
        window = y[-7:] if n >= 7 else y
        next_pred = float(np.mean(window))
    else:
        # Regression-based model (LR or RF)
        model = best_info["model"]
        next_pred = float(model.predict([[next_day_num]])[0])

    best_rmse = float(best_info["rmse"])
    best_mape = float(best_info["mape"])
    best_acc = float(best_info["accuracy"] * 100.0)  # to percentage

    return best_name, next_pred, best_rmse, best_mape, best_acc


def predict_depletion_days():
    """
    Main AI-based stock depletion prediction function.
    For each product, it:
    - Reads historical sales
    - Evaluates 3 models (MA, LR, RF)
    - Selects the best model
    - Estimates daily sales and days until stock runs out
    - Stores forecasts into ai_forecast
    - Stores model performance into model_performance
    """

    engine = get_sqlalchemy_engine()
    if engine is None:
        print("❌ Error: Could not create SQLAlchemy engine.")
        return

    try:
        # Load sales joined with products (to get current stock)
        sales_query = """
            SELECT 
                s.product_id,
                p.name AS product_name,
                s.sale_date,
                s.quantity_sold,
                p.quantity AS current_stock
            FROM sales s
            JOIN products p ON s.product_id = p.product_id
            ORDER BY s.product_id, s.sale_date;
        """

        sales_data = pd.read_sql(sales_query, engine)
        if sales_data.empty:
            print("⚠️ No sales data found. Cannot perform AI forecasting.")
            return

        print("📊 Loaded sales + product data for AI forecasting.")

        all_forecasts = []
        all_performance = []
        eval_time = datetime.now()

        # Group by product
        for product_id, group in sales_data.groupby("product_id"):
            group = group.sort_values("sale_date").reset_index(drop=True)
            y = group["quantity_sold"].values.astype(float)
            day_nums = np.arange(1, len(y) + 1)

            if len(y) < 15:
                # Not enough history for robust evaluation
                continue

            result = evaluate_models_for_product(y, day_nums)
            if result is None:
                continue

            best_name, next_pred, best_rmse, best_mape, best_acc = result

            current_stock = float(group["current_stock"].iloc[-1])
            product_name = group["product_name"].iloc[0]

            # Avoid division by zero
            if next_pred <= 0:
                days_left = None
            else:
                days_left = current_stock / next_pred

            all_forecasts.append({
                "product_name": product_name,
                "current_stock": current_stock,
                "daily_sales_est": round(next_pred, 2),
                "days_until_out": round(days_left, 1) if days_left is not None else None,
                "forecast_date": eval_time.date()
            })

            all_performance.append({
                "product_id": int(product_id),
                "product_name": product_name,
                "best_model": best_name,
                "rmse": round(best_rmse, 3),
                "mape": round(best_mape * 100.0, 2),
                "accuracy": round(best_acc, 2),
                "evaluated_at": eval_time
            })

        print("\n📊 AI Forecast: Predicted Days Until Stock Depletion\n")

        if not all_forecasts:
            print("Insufficient historical data available to generate reliable predictions.")
            return

        # Show forecasts on console
        forecast_df = pd.DataFrame(all_forecasts)
        print(forecast_df.to_string(index=False))

        # Show performance summary
        print("\n📈 Model Performance Summary (per product):\n")
        perf_df = pd.DataFrame(all_performance)
        print(perf_df.to_string(index=False))

        # Store into MySQL tables
        with engine.begin() as conn:
            # 1) Update ai_forecast table
            conn.execute(text("TRUNCATE TABLE ai_forecast"))
            insert_forecast_sql = text("""
                INSERT INTO ai_forecast
                    (product_name, current_stock, daily_sales_est, days_until_out, forecast_date)
                VALUES
                    (:product_name, :current_stock, :daily_sales_est, :days_until_out, :forecast_date)
            """)
            conn.execute(insert_forecast_sql, all_forecasts)

            # 2) Update model_performance table
            conn.execute(text("TRUNCATE TABLE model_performance"))
            insert_perf_sql = text("""
                INSERT INTO model_performance
                    (product_id, product_name, best_model, rmse, mape, accuracy, evaluated_at)
                VALUES
                    (:product_id, :product_name, :best_model, :rmse, :mape, :accuracy, :evaluated_at)
            """)
            conn.execute(insert_perf_sql, all_performance)

        print("\n✅ Forecasts saved to ai_forecast and model_performance tables.")

    except Exception as e:
        print(f"❌ Error during AI forecasting: {e}")


if __name__ == "__main__":
    predict_depletion_days()
