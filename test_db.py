from sqlalchemy import create_engine

DATABASE_URL = "postgresql+psycopg2://postgres:0911@localhost:5432/etl_pipeline"

try:
    engine = create_engine(DATABASE_URL)
    with engine.connect():
        print("✅ PostgreSQL Connected Successfully!")
except Exception as e:
    print(e)