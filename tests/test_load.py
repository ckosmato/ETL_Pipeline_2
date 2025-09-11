import pandas as pd
import pytest
from unittest.mock import patch, MagicMock
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from src.load import load

# Sample DataFrame
df = pd.DataFrame({
    "customer_id": ["CUST001", "CUST002"],
    "product_name": ["Monitor", "Tablet"],
    "quantity": [1, 2],
    "price_per_unit": [100, 200],
    "total_price": [100, 400],
    "transaction_date": pd.to_datetime(["2025-03-09", "2025-03-10"])
})


def test_load_success():
    with patch("src.load.sa.create_engine") as mock_create_engine:
        mock_engine = MagicMock()
        mock_create_engine.return_value = mock_engine

        with patch.object(pd.DataFrame, "to_sql", MagicMock()) as mock_to_sql:
            load(df, "user", "pass")

        mock_create_engine.assert_called_once_with(
            "postgresql://user:pass@localhost:5432/sales_db"
        )
        mock_to_sql.assert_called_once_with(
            'sales_transactions', con=mock_engine, if_exists='append', index=False
        )


def test_load_empty_dataframe(caplog):
    empty_df = pd.DataFrame()
    with caplog.at_level("WARNING"):
        load(empty_df, "user", "pass")
        assert "No data to load" in caplog.text


def test_load_integrity_error():
    with patch("src.load.sa.create_engine") as mock_create_engine:
        mock_engine = MagicMock()
        mock_create_engine.return_value = mock_engine

        with patch.object(pd.DataFrame, "to_sql", side_effect=IntegrityError("stmt", {}, "orig")):
            with pytest.raises(Exception, match="Database error"):
                load(df, "user", "pass")


def test_load_sqlalchemy_error():
    with patch("src.load.sa.create_engine") as mock_create_engine:
        mock_engine = MagicMock()
        mock_create_engine.return_value = mock_engine

        with patch.object(pd.DataFrame, "to_sql", side_effect=SQLAlchemyError("error")):
            with pytest.raises(Exception, match="Database error"):
                load(df, "user", "pass")


def test_load_unexpected_error():
    with patch("src.load.sa.create_engine") as mock_create_engine:
        mock_engine = MagicMock()
        mock_create_engine.return_value = mock_engine

        with patch.object(pd.DataFrame, "to_sql", side_effect=RuntimeError("boom")):
            with pytest.raises(Exception, match="Loading failed"):
                load(df, "user", "pass")
