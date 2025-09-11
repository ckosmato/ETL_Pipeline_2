'''
Load Module

Loads the tranformed pandas DataDrame into a postgresql database.

'''
import sqlalchemy as sa
import logging
import pandas
import psycopg2

logger = logging.getLogger(__name__)


def load(df, database, db_password):

    if df.empty:
        logger.warning("No data to load")
        return

    try:

        engine = sa.create_engine(
            f'postgresql://{database}:{db_password}@localhost:5432/sales_db')
        df.to_sql('sales_transactions', con=engine,
                  if_exists='append', index=False,)
        logger.info(f"Loaded {len(df)} rows into database successfully")

    except sa.exc.IntegrityError as e:
        logger.error(f"Database error: {e}")
        raise Exception(f"Database error: {e}")

    except sa.exc.SQLAlchemyError as e:
        logger.error(f"Database error: {e}")
        raise Exception(f"Database error: {e}")

    except Exception as e:
        logger.error(f"Loading failed: {e}")
        raise RuntimeError("Loading failed") from e
