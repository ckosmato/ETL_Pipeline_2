"""
Extraction Module

Provides the function which loads from csv file the data into a
structured pandas DataFrame ready for transformation.

"""
import pandas as pd
import logging


logger = logging.getLogger(__name__)


def extract(filepath):

    try:

        df = pd.read_csv(filepath)

        if len(df) == 0:
            logger.error(f"CSV file has headers but no rows: {filepath}")
            raise ValueError(f"CSV file is empty: {filepath}")

        return df

    except FileNotFoundError:
        logger.error(f"File not found: {filepath}")
        raise FileNotFoundError(f"File not found: {filepath}")

    except pd.errors.EmptyDataError:
        logger.error(f"CSV file is empty: {filepath}")
        raise ValueError(f"CSV file is empty: {filepath}")

    except pd.errors.ParserError:
        logger.error(f"Failed to parse CSV file: {filepath}")
        raise ValueError(f"Failed to parse CSV file: {filepath}")
