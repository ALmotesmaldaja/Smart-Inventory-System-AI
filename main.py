# Smart Inventory System for Supermarkets Using AI
# Developed by: Riyad, Almotasem, and Mahmoud
# University of Jordan - Computer Engineering Department

from Dashboard.app import run_dashboard
from ai_model.predict_stock import predict_sales_trend

def main():
    print("🧠 Smart Inventory System is starting...")
    print("Connecting to database...")
    print("Loading data...")
    print("Launching dashboard interface...")

    # Simulate starting the system
    run_dashboard()

if __name__ == "__main__":
    main()

