import pandas as pd
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

def load_data(file_path):
    """
    Loads data from CSV or Excel files into a pandas DataFrame.
    Returns the DataFrame or None if loading fails.
    """
    path = Path(file_path)
    
    if not path.exists():
        logger.error(f"File not found: {file_path}")
        return None

    logger.info(f"Attempting to load data from {file_path}")

    try:
        if path.suffix.lower() == '.csv':
            df = pd.read_csv(file_path)
            logger.info(f"Successfully loaded CSV: {file_path}")
            return df
        elif path.suffix.lower() in ['.xlsx', '.xls']:
            df = pd.read_excel(file_path)
            logger.info(f"Successfully loaded Excel: {file_path}")
            return df
        else:
            logger.warning(f"Unsupported file format: {file_path}")
            return None
            
    except pd.errors.EmptyDataError:
        logger.error(f"File is empty: {file_path}")
        return None
    except pd.errors.ParserError as e:
        logger.error(f"Error parsing file {file_path}: {e}")
        return None
    except Exception as e:
        logger.error(f"Unexpected error loading {file_path}: {e}")
        return None
