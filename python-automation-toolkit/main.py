import os
import sys
import logging
import argparse
import pandas as pd
from pathlib import Path
from automation import file_organizer, data_extractor, report_generator, scheduler

# Configure Logging
LOG_DIR = Path('logs')
LOG_DIR.mkdir(exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_DIR / 'automation.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("MainController")

DATA_INPUT_DIR = Path('data/input')
DATA_OUTPUT_DIR = Path('data/output')

def automation_job():
    """
    The main automation workflow:
    1. Organize files in input directory.
    2. Extract data from all supported files.
    3. Generate a consolidated report.
    """
    logger.info("--- Starting Automation Job ---")
    
    # 1. Organize Files
    file_organizer.organize_files(DATA_INPUT_DIR)
    
    # 2. Extract Data
    all_dataframes = []
    
    # Walk through the input directory to find organized files
    for root, dirs, files in os.walk(DATA_INPUT_DIR):
        for file in files:
            file_path = Path(root) / file
            # Skip hidden files or non-data files if necessary, handled by loader
            df = data_extractor.load_data(file_path)
            if df is not None:
                all_dataframes.append(df)
    
    # 3. Generate Report
    if all_dataframes:
        logger.info(f"Extracted data from {len(all_dataframes)} files. Consolidating...")
        try:
            # Concatenate all dataframes. 
            # Note: This assumes some schema compatibility or we just want a raw dump summary.
            consolidated_df = pd.concat(all_dataframes, ignore_index=True)
            
            report_path = DATA_OUTPUT_DIR / 'report.csv'
            report_generator.generate_report(consolidated_df, report_path)
            
        except Exception as e:
            logger.error(f"Error consolidating data: {e}")
    else:
        logger.warning("No valid data extracted. Skipping report generation.")

    logger.info("--- Automation Job Completed ---")

def main():
    parser = argparse.ArgumentParser(description="Python Automation Toolkit")
    parser.add_argument('--schedule', action='store_true', help="Run in scheduler mode (daily)")
    args = parser.parse_args()

    # Ensure directories exist
    DATA_INPUT_DIR.mkdir(parents=True, exist_ok=True)
    DATA_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if args.schedule:
        logger.info("Scheduler mode enabled.")
        # Schedule the job daily at 09:00 (example time)
        scheduler.run_scheduler(automation_job, daily_time="09:00")
    else:
        logger.info("Running immediate mode.")
        automation_job()
        logger.info("Done. Use --schedule to run daily.")

if __name__ == "__main__":
    main()
