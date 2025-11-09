

from sqlalchemy import create_engine, text
import urllib.parse
def create_connection():
    try:
        # ✅ SQLAlchemy connection string
       password = urllib.parse.quote_plus("Root@2025")  # ترميز الباسوورد الآمن
engine = create_engine(f"mysql+mysqlconnector://root:{password}@localhost/smart_inventory")
        print("✅ Connected to MySQL Database successfully via SQLAlchemy!")

        # 🔹 Test query to verify connection
        with engine.connect() as connection:
            result = connection.execute(text("SELECT NOW();"))
            current_time = result.scalar()
            print(f"🕓 Database connection test successful — Server time: {current_time}")

        return engine

    except Exception as e:
        print(f"❌ Error while connecting to MySQL: {e}")
        return None
