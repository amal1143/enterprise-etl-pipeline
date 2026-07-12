import json
import os


class JsonStorage:

    def __init__(self):
        self.folder = "data/raw"
        os.makedirs(self.folder, exist_ok=True)

    def save(self, filename, data):
        filepath = os.path.join(self.folder, filename)

        with open(filepath, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        print(f"Saved -> {filepath}")