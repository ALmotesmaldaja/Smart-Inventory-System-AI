def get_sqlalchemy_engine():
    """Return a SQLAlchemy engine instance for use in AI model evaluation."""
    username = "root"
    password = "Root@1234"   # ← عدلها فقط إذا غيرت الباسوورد
    database = "smart_inventory"

    try:
        engine = create_engine(
            f"mysql+mysqlconnector://{username}:{password}@localhost/{database}"
        )
        return engine

    except Exception as e:
        print(f"❌ Error creating SQLAlchemy engine: {e}")
        return None
