
from sqlalchemy import create_engine

def create_connection():
    try:
        # إنشاء اتصال باستخدام SQLAlchemy بدل mysql.connector
        engine = create_engine("mysql+mysqlconnector://root:Root@1234@localhost/smart_inventory")
        print("✅ Connected to MySQL Database successfully via SQLAlchemy!")
        return engine
    except Exception as e:
        print(f"❌ Error while connecting to MySQL: {e}")
        return None

