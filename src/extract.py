"""
Extraction Module

Provides the function which loads from csv file the data into a
structured pandas DataFrame ready for transformation.

"""
import pandas as pd
import logging
import traceback

logger = logging.getLogger(__name__)


def extract(filepath):

    try:
        df = pd.read_csv(filepath)
        return df

    except FileNotFoundError:
        logger.error(f"File not found: {filepath}")
        return None
    except pd.errors.ParserError:
        logger.error(f"Failed to parse CSV file: {filepath}")
        return None
    except Exception:
        logger.error(traceback.format_exc())
        return None
