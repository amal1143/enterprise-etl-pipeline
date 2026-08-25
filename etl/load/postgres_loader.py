from sqlalchemy import create_engine, text
from etl.utils.config import settings


DATABASE_URL = (
    f"postgresql+psycopg2://"
    f"{settings.DB_USER}:{settings.DB_PASSWORD}"
    f"@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"
)

engine = create_engine(DATABASE_URL)


def upsert_customers(customers):
    query = text("""
        INSERT INTO customers (
            customer_id,
            source,
            name,
            email,
            created_at
        )
        VALUES (
            :customer_id,
            :source,
            :name,
            :email,
            :created_at
        )
        ON CONFLICT (customer_id)
        DO UPDATE SET
            source = EXCLUDED.source,
            name = EXCLUDED.name,
            email = EXCLUDED.email,
            created_at = EXCLUDED.created_at,
            updated_at = CURRENT_TIMESTAMP
    """)

    with engine.begin() as connection:
        for customer in customers:
            connection.execute(query, customer)

    print(f"{len(customers)} customer records loaded successfully.")