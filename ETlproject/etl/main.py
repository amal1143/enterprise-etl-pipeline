from etl.extract.stripe_extractor import fetch_all_customers
from etl.transform.clean_customers import clean_customers
from etl.load.postgres_loader import upsert_customers


def run_pipeline():

    print("Starting ETL pipeline...")

    # 1. Extract
    print("Extracting data...")
    raw_data = fetch_all_customers()

    # 2. Transform
    print("Transforming data...")
    transformed_data = clean_customers(raw_data)

    # 3. Convert Polars DataFrame to records
    records = transformed_data.to_dicts()

    # 4. Load
    print("Loading data into PostgreSQL...")
    upsert_customers(records)

    print("ETL pipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()