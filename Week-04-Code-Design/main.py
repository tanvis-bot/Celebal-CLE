
import logging

from config.config import (
    INPUT_FILE,
    LOG_LEVEL,
    OUTPUT_FILE,
)
from src.data_cleaner import clean_data, save_cleaned_data
from src.data_reader import read_data

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():
    print("Starting data processing...")

    df = read_data(INPUT_FILE)

    print("Original dataset shape:", df.shape)

    cleaned_df = clean_data(df)

    print("Cleaned dataset shape:", cleaned_df.shape)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    save_cleaned_data(cleaned_df, OUTPUT_FILE)

    print("Data processing completed!")


if __name__ == "__main__":
    main()
