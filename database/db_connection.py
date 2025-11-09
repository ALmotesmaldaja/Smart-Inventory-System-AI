from sqlalchemy import create_engine
import urllib.parse

def create_connection():
    try:
        # 🔹 ترميز كلمة المرور لتفادي مشاكل الرموز مثل @
        password = urllib.parse.quote_plus("Root@2025")

        # 🔹 إنشاء الاتصال باستخدام SQLAlchemy
        engine = create_engine(f"mysql+mysqlconnector://root:{password}@localhost/smart_inventory")

        print("✅ Connected to MySQL Database successfully via SQLAlchemy!")
        return engine

    except Exception as e:
        print(f"❌ Error while connecting to MySQL: {e}")
        return None
