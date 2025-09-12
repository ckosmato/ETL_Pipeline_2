"""
Transform Module

Provides functions to clean, validate, and normalize raw sales data
from  CSV into a structured pandas DataFrame ready for database insertion.

Key transformations include:
- Removing duplicates and unsalvageable nulls
- Filling missing numeric values based on related columns
- Correcting outliers in quantity and total price
- Rounding numeric columns for consistent precision
- Normalizing product names
- Parsing and filtering transaction dates

"""

import pandas as pd
import logging


logger = logging.getLogger(__name__)


def transform(df):

    try:
        clean_df = df.copy()
        # Dropping Duplicates
        clean_df = clean_df.drop_duplicates()

        # Fill in nulls with aggregation of data
        clean_df['total_price'] = clean_df['total_price'].fillna(
            clean_df['quantity'] * clean_df['price_per_unit'])

        clean_df['price_per_unit'] = clean_df['price_per_unit'].fillna(
            clean_df['total_price'] / clean_df['quantity'])

        clean_df['quantity'] = clean_df['quantity'].fillna(
            clean_df['total_price'] / clean_df['price_per_unit'])

        # Flagging rows in columns where there is an unmatch value or duplicate transaction_ids
        clean_df['needs_review'] = (
            (clean_df['total_price'].round(2) !=
             (clean_df['price_per_unit'] * clean_df['quantity']).round(2)) | (clean_df.duplicated('transaction_id')))

        # Round up numbers to be in correct format for analysis
        clean_df['quantity'] = clean_df['quantity'].round(2)
        clean_df['price_per_unit'] = clean_df['price_per_unit'].round(2)
        clean_df['total_price'] = clean_df['total_price'].round(2)

        # Validating product name by normalization
        clean_df['product_name'] = clean_df['product_name'].astype(
            str).str.strip().str.lower().str.capitalize()

        # Transforming date to correct format and dropping invalid dates
        date1 = pd.to_datetime(clean_df['transaction_date'],
                               errors='coerce', format='%Y-%m-%d')
        date2 = pd.to_datetime(clean_df['transaction_date'],
                               errors='coerce', format='%d/%m/%Y')
        clean_df['transaction_date'] = date1.fillna(date2)
        clean_df = clean_df.drop(
            clean_df[clean_df.transaction_date < '01.01.2025'].index)

        return clean_df

    except KeyError as e:
        logger.error(f"Missing required column: {e}")
        raise

    except TypeError as e:
        logger.error(f"Type error in transformation: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected transformation error: {e}")
        raise RuntimeError("Transformation failed") from e
