

from sqlalchemy import create_engine, text

def create_connection():
    try:
        # ✅ SQLAlchemy connection string
        engine = create_engine("mysql+mysqlconnector://root:Root%402025@localhost/smart_inventory")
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
