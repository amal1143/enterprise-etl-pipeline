import os
import pandas as pd


class SaveCSV:

    def save(self, data):

        os.makedirs("data/processed", exist_ok=True)

        df = pd.DataFrame(data)

        file_path = "data/processed/users.csv"

        df.to_csv(file_path, index=False)

        print(f"✅ CSV saved successfully: {file_path}")