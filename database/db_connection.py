from sqlalchemy import create_engine

def get_sqlalchemy_engine():
    username = "root"
    password = "Root@1234"
    database = "smart_inventory"

    try:
        engine = create_engine(
            f"mysql+mysqlconnector://{username}:{password}@localhost/{database}"
        )
        return engine

    except Exception as e:
        print(f"❌ Error creating SQLAlchemy engine: {e}")
        return None
