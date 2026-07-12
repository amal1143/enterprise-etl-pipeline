import requests
from app.config.settings import STRIPE_API_KEY
from app.utils.retry import retry_request


class StripeClient:

    BASE_URL = "https://api.stripe.com/v1/customers"

    def get_customers(self):

        response = retry_request(
            requests.get,
            self.BASE_URL,
            headers={
                "Authorization": f"Bearer {STRIPE_API_KEY}"
            }
        )

        response.raise_for_status()

        return response.json()