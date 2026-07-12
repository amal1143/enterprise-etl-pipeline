import requests
from tenacity import retry, stop_after_attempt, wait_fixed
from app.config.logging_config import logger


class BaseAPIClient:
    def __init__(self, base_url, headers=None):
        self.base_url = base_url
        self.headers = headers or {}

    @retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
    def get(self, endpoint, params=None):

        url = f"{self.base_url}{endpoint}"

        try:
            response = requests.get(
                url,
                headers=self.headers,
                params=params,
                timeout=30
            )

            response.raise_for_status()

            logger.info(f"GET Success: {url}")

            return response.json()

        except requests.exceptions.RequestException as e:

            logger.error(f"GET Failed: {url}")

            logger.error(str(e))

            raise