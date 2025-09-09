"""
ETL Pipeline Entry Point

Loads configuration, sets up logging, ensures folder structure, 
and runs the ETL pipeline.

"""

import logging
import traceback
from src.utils.logger import setup_logging
from src.utils.config import Configurator
from src.extract import extract
from src.transfrom import transform
from src.load import load


setup_logging()

logger = logging.getLogger(__name__)


def main():
    try:
        config = Configurator()
        logger.info('Starting extraction of data from dataset')
        df = extract(config.filepath)
        logger.info(f'Extraction finished. Rows extracted: {len(df)}')

        logger.info('Starting transformation of extracted data')
        df = transform(df)
        logger.info(
            f'Transformation finished. Rows after transform: {len(df)}')

        logger.info('Starting loading of transformed data into database')
        load(df, config.database, config.password)
        logger.info('Loading finished successfully')

    except Exception:
        logger.error("Unexpected error in ETL pipeline")
        logger.error(traceback.format_exc())


if __name__ == '__main__':
    main()
