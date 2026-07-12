from sqlalchemy import text
from app.load.database import engine


def create_users_table():
    query = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name VARCHAR(100),
        username VARCHAR(100),
        email VARCHAR(150),
        phone VARCHAR(50),
        website VARCHAR(100)
    );
    """

    with engine.connect() as conn:
        conn.execute(text(query))
        conn.commit()

    print("✅ Users table is ready.")