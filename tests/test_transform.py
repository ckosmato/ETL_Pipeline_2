import pandas as pd
from src.transform import transform
import pytest


df = pd.DataFrame({
    "transaction_id": ["test1", "test2", "test3", "test1", "test5", "test6"],
    "customer_id": ["CUST001", "CUST002", "CUST003", "CUST001", "CUST005", "CUST006"],
    "product_name": ["Monitor", " Tablet", "PRINTER", "Monitor", "Printer", "Tablet"],
    "quantity": [12.0, None, 2.0, 12.0, 2.0, 9999.0],
    "price_per_unit": [100.0, 150.0, None, 100.0, 70.0, 200.0],
    "total_price": [None, 1500.0, 500.0, None, 140.0, 200.0],
    "transaction_date": ["2025-03-09", "23/09/2025", "2025-08-21", "2025-03-09", "05/05/1994", "2025-02-06"]
})

df_clean = pd.DataFrame({
    "transaction_id": ["test1", "test2", "test3", "test6"],
    "customer_id": ["CUST001", "CUST002", "CUST003", "CUST006"],
    "product_name": ["Monitor", "Tablet", "Printer", "Tablet"],
    "quantity": [12.0, 10.0, 2.0, 9999.0],
    "price_per_unit": [100.0, 150.0, 250.0, 200.0],
    "total_price": [1200.0, 1500.0, 500.0, 200.00],
    "transaction_date": pd.to_datetime(["2025-03-09", "2025-09-23", "2025-08-21", "2025-02-06"]),
    "needs_review": [False, False, False, True]
})

df_missing_col = pd.DataFrame({
    "customer_id": ["CUST001", "CUST002", "CUST003", "CUST001", "CUST005"],
    "quantity": [12.0, None, 2.0, 12.0, 2.0],
    "price_per_unit": [100.0, 150.0, None, 100.0, 70.0],
    "total_price": [None, 1500.0, 500.0, None, 140.0],
    "transaction_date": ["2025-03-09", "23/09/2025", "2025-08-21", "2025-03-09", "05/05/1994"]
})
df_wrong_type = pd.DataFrame({
    "customer_id": ["CUST001", "CUST002", "CUST003", "CUST001", "CUST005"],
    "quantity": ['12.0', None, '2.0', '12.0', '2.0'],
    "price_per_unit": [100.0, 150.0, None, 100.0, 70.0],
    "total_price": [None, 1500.0, 500.0, None, 140.0],
    "transaction_date": ["2025-03-09", "23/09/2025", "2025-08-21", "2025-03-09", "05/05/1994"]
})


def test_transform_success():
    result = transform(df)
    pd.testing.assert_frame_equal(
        result.reset_index(drop=True),
        df_clean.reset_index(drop=True),
        check_like=True
    )


def test_transform_missing_column():
    with pytest.raises(KeyError):
        transform(df_missing_col)


def test_transform_wrong_type():
    with pytest.raises(TypeError):
        transform(df_wrong_type)


def test_transform_runtime_error(monkeypatch):
    def bad_drop_duplicates(*args, **kwargs):
        raise RuntimeError("boom")
    monkeypatch.setattr(pd.DataFrame, "drop_duplicates", bad_drop_duplicates)

    with pytest.raises(RuntimeError, match="Transformation failed"):
        transform(df)
