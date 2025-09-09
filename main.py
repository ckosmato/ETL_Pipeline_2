"""
ETL Pipeline Entry Point

Loads configuration, sets up logging, ensures folder structure, 
and runs the ETL pipeline.

Usage:
    python main.py
"""

import logging
from src.utils.logger import setup_logging
from src.utils.config import Configurator
from src.extract import extract
from src.transfrom import transform
from src.load import load


setup_logging()

logger = logging.getLogger(__name__)


def main():
    config = Configurator()
    logger.info('Starting extraction of data from dataset')
    df = extract(config.filepath)
    logger.info('Extraction of data from dataset finished')

    logger.info('Starting transformation of extracted data')
    df = transform(df)
    logger.info('Transformation of extracted data finished')

    logger.info('Starting loading of transformed data into database')
    load(df, config.database, config.password)
    logger.info('Loading of transformed data into database finished')


if __name__ == '__main__':
    main()
