from app.load.database import engine


def test_database_connection():
    with engine.connect() as conn:
        assert conn is not None