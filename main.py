# Smart Inventory System for Supermarkets Using AI
# Developed by: Riyad, Almotesm, and Mahmoud
# University of Jordan - Computer Engineering Department

import os
import subprocess
from dashboard.app import run_dashboard
from ai_model.predict_stock import predict_sales_trend
from ai_model.predict_depletion import predict_depletion_days  # ✅ إضافة وحدة التنبؤ

def main():
    print("🧠 Smart Inventory System is initializing...")
    print("Connecting to database...")
    print("Loading data...")

    # تشغيل النظام الأساسي
    run_dashboard()

    # 🧠 تشغيل وحدة الذكاء الاصطناعي للتنبؤ
    print("\n🔍 Running AI Prediction Module...")
    predict_depletion_days()

    # 📊 فتح Power BI بعد اكتمال التنبؤ
    try:
        power_bi_path = r"C:\Program Files\Microsoft Power BI Desktop\bin\PBIDesktop.exe"
        report_path = r"C:\Users\admin\Smart-Inventory-System-AI\dashboard\SmartInventoryDashboard.pbix"

        if os.path.exists(power_bi_path) and os.path.exists(report_path):
            subprocess.Popen([power_bi_path, report_path])
            print("📊 Power BI Dashboard is launching...")
        else:
            print("⚠️ Power BI or report file not found. Please check paths.")
    except Exception as e:
        print(f"❌ Error launching Power BI: {e}")

if __name__ == "__main__":
    main()
