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
import numpy as np
import logging


logger = logging.getLogger(__name__)


def transform(df):

    try:

        # Dropping Duplicates and Nulls in unsalvable data
        df = df.drop_duplicates()

        df = df.dropna(subset=['quantity', 'price_per_unit',
                               'total_price'], how='all')

        # Fill in nulls with aggregation of data
        df['total_price'] = df['total_price'].fillna(
            df['quantity'] * df['price_per_unit'])

        df['price_per_unit'] = df['price_per_unit'].fillna(
            df['total_price'] / df['quantity'])

        df['quantity'] = df['quantity'].fillna(
            df['total_price'] / df['price_per_unit'])

        # Dropping remaining nulls if for example two of the three columns are nulls
        df = df.dropna(subset=['quantity', 'price_per_unit', 'total_price'])

        # Correcting quantity in columns where there is an outlier
        condition = df['quantity'] > 20.0
        correct = df['total_price'] / df['price_per_unit']
        df['quantity'] = np.where(condition, correct, df['quantity'])

        # Correcting total price in columns where there is an outlier
        condition = df['total_price'] != df['price_per_unit'] * df['quantity']
        correct = df['price_per_unit'] * df['quantity']
        df['total_price'] = np.where(condition, correct, df['total_price'])

        # Round up numbers to be in correct format for analysis
        df['quantity'] = df['quantity'].round(2)
        df['price_per_unit'] = df['price_per_unit'].round(2)
        df['total_price'] = df['total_price'].round(2)

        # Validating product name by normalization
        df['product_name'] = df['product_name'].astype(
            str).str.strip().str.lower().str.capitalize()

        # Transforming date to correct format and dropping invalid dates
        date1 = pd.to_datetime(df['transaction_date'],
                               errors='coerce', format='%Y-%m-%d')
        date2 = pd.to_datetime(df['transaction_date'],
                               errors='coerce', format='%d/%m/%Y')
        df['transaction_date'] = date1.fillna(date2)
        df = df.drop(df[df.transaction_date < '01.01.2025'].index)

        return df

    except KeyError as e:
        logger.error(f"Missing required column: {e}")
        raise

    except TypeError as e:
        logger.error(f"Type error in transformation: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected transformation error: {e}")
        raise RuntimeError("Transformation failed") from e
