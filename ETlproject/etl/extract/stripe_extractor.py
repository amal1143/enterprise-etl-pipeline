import json
from pathlib import Path

RAW_FILE = Path("data/raw/stripe_customers.json")


def fetch_all_customers():
    """Simulate Stripe API extraction"""

    with open(RAW_FILE, "r", encoding="utf-8") as file:
        customers = json.load(file)

    return customers