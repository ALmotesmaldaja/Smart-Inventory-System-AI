from sqlalchemy import create_engine
import urllib.parse

def get_sqlalchemy_engine():
    username = "root"
    password = "Root@1234"  # يحتوي على @ ويجب ترميزه
    database = "smart_inventory"

    # ترميز كلمة المرور لحل مشكلة @
    encoded_password = urllib.parse.quote(password)

    try:
        engine = create_engine(
            f"mysql+mysqlconnector://{username}:{encoded_password}@localhost/{database}"
        )
        print("✅ SQLAlchemy Engine Created Successfully!")
        return engine

    except Exception as e:
        print(f"❌ Error creating SQLAlchemy engine: {e}")
        return None
