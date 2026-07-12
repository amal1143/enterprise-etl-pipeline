import os


class CSVWriter:

    def __init__(self):
        self.output_folder = "data/processed"
        os.makedirs(self.output_folder, exist_ok=True)

    def save(self, dataframe, filename):

        filepath = os.path.join(self.output_folder, filename)

        dataframe.to_csv(filepath, index=False)

        print(f"Saved -> {filepath}")

        return filepath