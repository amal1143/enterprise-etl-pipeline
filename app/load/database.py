from sqlalchemy import create_engine

DATABASE_URL = "sqlite:///etl_pipeline.db"

engine = create_engine(DATABASE_URL, echo=True)