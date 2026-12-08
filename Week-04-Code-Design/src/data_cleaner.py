
import pandas as pd


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean taxi data by handling nulls, dates and duplicates."""

    cleaned_df = df.copy()

    # Convert pickup and drop-off columns into datetime
    date_columns = [
        "tpep_pickup_datetime",
        "tpep_dropoff_datetime"
    ]

    for column in date_columns:
        if column in cleaned_df.columns:
            cleaned_df[column] = pd.to_datetime(
                cleaned_df[column],
                errors="coerce"
            )

    # Remove rows with missing values
    cleaned_df = cleaned_df.dropna()

    # Remove duplicate records
    cleaned_df = cleaned_df.drop_duplicates()

    return cleaned_df


def save_cleaned_data(
    df: pd.DataFrame,
    output_path: str
) -> None:
    """Save cleaned DataFrame as a Parquet file."""

    df.to_parquet(output_path, index=False)
    print("Cleaned data saved successfully!")
