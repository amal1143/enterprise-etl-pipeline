import requests


class UserExtractor:
    URL = "https://jsonplaceholder.typicode.com/users"

    def extract(self):
        print("Extracting users...")

        response = requests.get(self.URL, timeout=30)
        response.raise_for_status()

        return response.json()