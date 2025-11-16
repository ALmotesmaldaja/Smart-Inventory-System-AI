import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error
from database.db_connection import create_connection
from datetime import datetime


def predict_depletion_days():
    """
    AI-based prediction for estimated number of days until each product runs out of stock.
    This version includes:
    - Data cleaning
    - Basic data validation
    - Model quality checks (R², MAE)
    """

    connection = None

    try:
        # 1) الاتصال بقاعدة البيانات
        connection = create_connection()
        if connection is None:
            print("❌ Could not establish a database connection. AI module aborted.")
            return

        # 2) جلب البيانات من جدول المبيعات + المنتجات
        sales_query = """
            SELECT 
                s.product_id, 
                p.name, 
                s.sale_date, 
                s.quantity_sold, 
                p.quantity AS current_stock
            FROM sales s
            JOIN products p 
                ON s.product_id = p.product_id
            ORDER BY s.product_id, s.sale_date;
        """

        sales_data = pd.read_sql(sales_query, connection)

        if sales_data.empty:
            print("⚠️ No sales data found. AI cannot generate predictions.")
            return

        # 3) تنظيف البيانات (Data Cleaning)
        # حذف الصفوف التي تحتوي على قيم مفقودة في الحقول الأساسية
        sales_data = sales_data.dropna(
            subset=["product_id", "sale_date", "quantity_sold", "current_stock"]
        )

        # التأكد من أن الكميات أعداد رقمية
        sales_data["quantity_sold"] = pd.to_numeric(
            sales_data["quantity_sold"], errors="coerce"
        )
        sales_data["current_stock"] = pd.to_numeric(
            sales_data["current_stock"], errors="coerce"
        )

        # حذف أي صف فيه قيم غير رقمية بعد التحويل
        sales_data = sales_data.dropna(subset=["quantity_sold", "current_stock"])

        # حذف القيم السالبة أو الصفرية من المبيعات (قيم غير منطقية للتنبؤ)
        sales_data = sales_data[sales_data["quantity_sold"] > 0]

        if sales_data.empty:
            print("⚠️ All cleaned sales data became invalid. No predictions can be made.")
            return

        # تحويل التاريخ إلى نوع تاريخي وترتيب السجلات زمنياً
        sales_data["sale_date"] = pd.to_datetime(sales_data["sale_date"])
        sales_data = sales_data.sort_values(["product_id", "sale_date"])

        predictions = []

        # 4) التنبؤ لكل منتج على حدة
        for product_id, group in sales_data.groupby("product_id"):
            # تنظيف إضافي لكل منتج
            group = group.dropna(subset=["quantity_sold", "current_stock"])
            group = group[group["quantity_sold"] > 0]

            if len(group) < 3:
                # بيانات قليلة جداً لا تكفي لنموذج تنبؤ
                continue

            # إعادة الترتيب حسب التاريخ
            group = group.sort_values("sale_date").reset_index(drop=True)

            # تحويل التاريخ إلى رقم يوم (day_num) ليستخدم في الـ Regression
            group["day_num"] = (group["sale_date"] - group["sale_date"].min()).dt.days + 1

            X = group[["day_num"]]
            y = group["quantity_sold"].astype(float)

            # نموذج الانحدار الخطي
            model = LinearRegression()
            model.fit(X, y)

            # التنبؤ على البيانات الحالية لحساب جودة النموذج
            y_pred = model.predict(X)

            # 5) قياس جودة النموذج (R² و MAE)
            r2 = r2_score(y, y_pred)
            mae = mean_absolute_error(y, y_pred)

            # إذا كان النموذج ضعيف جداً نتجاهل التنبؤ لهذا المنتج
            if r2 < 0.3:
                # نموذج ضعيف → اتجاه البيع غير واضح
                continue

            # التنبؤ بالمبيعات لليوم القادم (trend)
            next_day_num = group["day_num"].max() + 1
            avg_sales = model.predict([[next_day_num]])[0]

            # إذا التريند سلبي أو صفر → لا يمكن التنبؤ
            if avg_sales <= 0:
                continue

            current_stock = float(group["current_stock"].iloc[-1])
            if current_stock <= 0:
                continue

            # حساب عدد الأيام المتبقية حتى نفاد المخزون
            days_left = current_stock / avg_sales

            # ضمان أن عدد الأيام لا يقل عن 1 يوم
            days_left = max(days_left, 1.0)

            # تصنيف مستوى الخطورة حسب عدد الأيام المتبقية
            if days_left <= 3:
                risk_level = "High"
            elif days_left <= 7:
                risk_level = "Medium"
            else:
                risk_level = "Low"

            predictions.append({
                "product": group["name"].iloc[0],
                "current_stock": int(round(current_stock)),
                "daily_sales_est": round(avg_sales, 2),
                "days_until_out": int(round(days_left)),
                "risk_level": risk_level,
                "r2_score": round(r2, 3),
                "mae": round(mae, 3),
                "unit": "days"
            })

        print("\n📊 AI Forecast: Predicted Days Until Stock Depletion (with quality metrics)\n")

        if not predictions:
            print("⚠️ No reliable predictions could be generated. Data may be too noisy or insufficient.")
            return

        results_df = pd.DataFrame(predictions)
        # ترتيب الأعمدة بشكل واضح
        results_df = results_df[
            [
                "product",
                "current_stock",
                "daily_sales_est",
                "days_until_out",
                "unit",
                "risk_level",
                "r2_score",
                "mae",
            ]
        ]
        print(results_df.to_string(index=False))

    except Exception as e:
        print(f"❌ Error while running AI depletion prediction: {e}")

    finally:
        # إغلاق اتصال SQLAlchemy إن وجد
        try:
            if connection is not None and hasattr(connection, "dispose"):
                connection.dispose()
                print("🔒 Database connection closed.")
        except:
            pass


if __name__ == "__main__":
    predict_depletion_days()
