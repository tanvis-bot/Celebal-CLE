import pandas as pd

from src.data_cleaner import clean_data


def test_clean_data_removes_missing_values():
    df = pd.DataFrame({
        "name": ["Tanvi", None, "A"],
        "age": [22, 25, 30]
    })

    result = clean_data(df)

    assert len(result) == 2
    assert result.isnull().sum().sum() == 0


def test_clean_data_removes_duplicates():
    df = pd.DataFrame({
        "name": ["Tanvi", "Tanvi", "A"],
        "age": [22, 22, 30]
    })

    result = clean_data(df)

    assert len(result) == 2


def test_clean_data_converts_dates():
    df = pd.DataFrame({
        "tpep_pickup_datetime": ["2016-01-01 10:00:00"]
    })

    result = clean_data(df)

    assert pd.api.types.is_datetime64_any_dtype(
        result["tpep_pickup_datetime"]
    )
    