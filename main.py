# ===============================================================
# Smart Inventory System for Supermarkets Using Artificial Intelligence
# Developed by: Riyad, Almotasem, and Mahmoud
# University of Jordan - Department of Computer Engineering
# ===============================================================

from Dashboard.app import run_dashboard
from ai_model.predict_stock import predict_sales_trend
from ai_model.predict_depletion import predict_depletion_days

def main():
    print("🧠 Smart Inventory System is starting up...")
    print("Connecting to the MySQL database...")
    print("Loading inventory and sales data...")
    
    # 🧩 Step 1: Run AI Predictions
    print("\n🤖 Running AI models for inventory forecasting...\n")
    try:
        predict_sales_trend()
        predict_depletion_days()
        print("\n✅ AI predictions completed successfully.\n")
    except Exception as e:
        print(f"⚠️ AI module encountered an error: {e}\n")

    # 🧩 Step 2: Launch Dashboard
    print("📊 Launching interactive dashboard interface...")
    run_dashboard()

if __name__ == "__main__":
    main()
