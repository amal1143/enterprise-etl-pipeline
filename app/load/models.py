from sqlalchemy import (
    Column,
    Integer,
    String,
    create_engine
)
from sqlalchemy.orm import declarative_base
from app.config.settings import DATABASE_URL

Base = declarative_base()

engine = create_engine(DATABASE_URL)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    username = Column(String(100))
    email = Column(String(150))
    phone = Column(String(50))
    website = Column(String(100))


def create_tables():
    Base.metadata.create_all(engine)