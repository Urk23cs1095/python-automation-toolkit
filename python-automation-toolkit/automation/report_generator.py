import pandas as pd
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

def generate_report(df, output_path):
    """
    Generates summary statistics from a DataFrame and saves to a CSV file.
    """
    if df is None or df.empty:
        logger.warning("No data provided for report generation.")
        return

    output_file = Path(output_path)
    
    # Ensure output directory exists
    output_file.parent.mkdir(parents=True, exist_ok=True)

    logger.info("Generating report...")

    try:
        # Generate summary statistics
        summary = df.describe(include='all')
        
        # Save to CSV
        summary.to_csv(output_file)
        logger.info(f"Report successfully saved to {output_path}")
        
    except Exception as e:
        logger.error(f"Error generating report: {e}")
