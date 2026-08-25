from etl.extract.stripe_extractor import fetch_all_customers
from etl.transform.clean_customers import clean_customers

raw_data = fetch_all_customers()
df = clean_customers(raw_data)

print(df)