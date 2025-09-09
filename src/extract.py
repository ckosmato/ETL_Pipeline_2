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
    except Exception as e:
        logger.error(traceback.format_exc())
