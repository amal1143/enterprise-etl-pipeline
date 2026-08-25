from sqlalchemy import create_engine, text
from etl.utils.config import settings


DATABASE_URL = (
    f"postgresql+psycopg2://"
    f"{settings.DB_USER}:{settings.DB_PASSWORD}"
    f"@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"
)

print("Database:", settings.DB_NAME)
print("Host:", settings.DB_HOST)
print("User:", settings.DB_USER)
print("Port:", settings.DB_PORT)


engine = create_engine(DATABASE_URL)


try:

    with engine.connect() as connection:

        print("PostgreSQL connection successful!")

        result = connection.execute(
            text("SELECT current_database();")
        )

        print("Current database:", result.scalar())

        result = connection.execute(
            text("""
                SELECT EXISTS (
                    SELECT 1
                    FROM information_schema.tables
                    WHERE table_name = 'customers'
                );
            """)
        )

        print("Customers table exists:", result.scalar())


except Exception as e:

    print("PostgreSQL connection failed!")
    print("Error:", e)