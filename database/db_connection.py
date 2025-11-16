import mysql.connector
from mysql.connector import Error
from sqlalchemy import create_engine

def create_connection():
    """Create a connection using both mysql.connector and SQLAlchemy."""
    try:
        # MySQL login info
        user = "root"
        password = "Root@2025"
        host = "localhost"
        database = "smart_inventory"

        # -------- SQLAlchemy Engine (لـ pandas & AI) --------
        engine = create_engine(
            f"mysql+mysqlconnector://{user}:{password}@{host}/{database}"
        )
        print("✅ Connected to MySQL Database successfully via SQLAlchemy!")

        # -------- mysql.connector (للاستخدام التقليدي) --------
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )

        if connection.is_connected():
            return engine  # نرجّع الـ engine لأنه المطلوب للـ pandas

    except Error as e:
        print(f"❌ Error while connecting to MySQL: {e}")
        return None
