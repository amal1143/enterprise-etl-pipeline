from etl.extract.stripe_extractor import fetch_all_customers

customers = fetch_all_customers()

print(f"Total customers fetched: {len(customers)}")

for customer in customers:
    print(customer)