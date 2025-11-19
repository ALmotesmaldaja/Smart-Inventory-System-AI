from sqlalchemy import create_engine

def create_connection():
    username = "root"
    password = "Root@1234"   # ← عدلها حسب كلمة مرورك
    database = "smart_inventory"

    try:
        engine = create_engine(
            f"mysql+mysqlconnector://{username}:{password}@localhost/{database}"
        )
        print("✅ Connected to MySQL Database successfully via SQLAlchemy!")
        return engine

    except Exception as e:
        print(f"❌ Error while connecting to MySQL: {e}")
        return None
