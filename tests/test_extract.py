from src.extract import extract
import pandas as pd
import pytest

df = pd.DataFrame({
    "customer_id": ["CUST001", "CUST002", "CUST003", "CUST001", "CUST005"],
    "product_name": ["Monitor", " Tablet", "PRINTER", "Monitor", "Printer"],
    "quantity": [12.0, None, 2.0, 12.0, 2.0],
    "price_per_unit": [100.0, 150.0, None, 100.0, 70.0],
    "total_price": [None, 1500.0, 500.0, None, 140.0],
    "transaction_date": ["2025-03-09", "23/09/2025", "2025-08-21", "2025-03-0", "1994/05/05"]
})

df_empty = pd.DataFrame({
    "customer_id": [],
    "product_name": [],
    "quantity": [],
    "price_per_unit": [],
    "total_price": [],
    "transaction_date": []
})


def test_extract_success(tmp_path):

    temp_file = tmp_path / "test_data.csv"
    df.to_csv(temp_file, index=False)

    result = extract(temp_file)

    pd.testing.assert_frame_equal(result, df)


def test_extract_empty_data(tmp_path):

    temp_file = tmp_path / "empty_data.csv"
    df_empty.to_csv(temp_file, index=False)

    with pytest.raises(ValueError):
        extract(temp_file)


def test_extract_empty_file(tmp_path):

    temp_file = tmp_path / "empty_file.csv"
    temp_file.write_text("")

    with pytest.raises(ValueError):
        extract(temp_file)


def test_extract_file_not_found():

    temp_file = "non_existent.csv"

    with pytest.raises(FileNotFoundError):
        extract(temp_file)


def test_extract_bad_format_csv(tmp_path):

    temp_file = tmp_path / "bad_format.csv"
    temp_file.write_text("bad format")

    with pytest.raises(ValueError):
        extract(temp_file)
