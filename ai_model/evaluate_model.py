import numpy as np
import pandas as pd
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error
from database.db_connection import get_sqlalchemy_engine


def evaluate_model():
    try:
        engine = get_sqlalchemy_engine()

        if engine is None:
            print("❌ No database engine available")
            return

        query = """
            SELECT product_id, quantity_sold, sale_date
            FROM sales
            ORDER BY product_id, sale_date
        """
        df = pd.read_sql(query, engine)

        print("📊 Loaded sales data for evaluation")

        results = {}

        for product_id in df["product_id"].unique():
            data = df[df["product_id"] == product_id]["quantity_sold"].values

            if len(data) < 7:
                continue

            real = data[7:]
            predicted = []

            # 🔵 Moving Average (7 days)
            for i in range(7, len(data)):
                moving_avg = np.mean(data[i-7:i])
                predicted.append(moving_avg)

            rmse = np.sqrt(mean_squared_error(real, predicted))
            mape = mean_absolute_percentage_error(real, predicted)

            results[product_id] = {
                "RMSE": round(rmse, 3),
                "MAPE": round(mape * 100, 2),
                "Accuracy %": round(100 - (mape * 100), 2)
            }

        print("\n📈 Model Evaluation Results:")
        for pid, res in results.items():
            print(f"\nProduct {pid}:")
            print(f"   RMSE: {res['RMSE']}")
            print(f"   MAPE: {res['MAPE']}%")
            print(f"   Accuracy: {res['Accuracy %']}%")

    except Exception as e:
        print(f"❌ Error evaluating model: {e}")


if __name__ == "__main__":
    evaluate_model()
