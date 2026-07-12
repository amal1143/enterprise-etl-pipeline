from app.extract.users import UserExtractor
from app.transform.clean import DataCleaner
from app.load.save_csv import SaveCSV
from app.load.load_users import UserLoader
from app.utils.logger import logger


def main():
    print("Starting ETL Pipeline...")

    logger.info("ETL Pipeline Started")

    extractor = UserExtractor()
    data = extractor.extract()

    cleaner = DataCleaner()
    clean_data = cleaner.clean(data)

    saver = SaveCSV()
    saver.save(clean_data)

    loader = UserLoader()
    loader.load()

    logger.info("ETL Pipeline Completed")

    print("✅ Enterprise ETL Pipeline Completed")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        logger.exception(e)
        print("❌", e)