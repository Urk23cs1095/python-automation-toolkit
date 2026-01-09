import schedule
import time
import logging
import threading

logger = logging.getLogger(__name__)

def run_scheduler(job_func, interval_seconds=None, daily_time=None):
    """
    Runs a scheduled job.
    If interval_seconds is provided, runs every X seconds (good for testing).
    If daily_time is provided (HH:MM), runs daily at that time.
    This function blocks, so it should ideally be run in the main loop or a thread if needed,
    but for this task we will likely run it in a loop in main.
    """
    
    if interval_seconds:
        schedule.every(interval_seconds).seconds.do(job_func)
        logger.info(f"Scheduled job every {interval_seconds} seconds.")
    
    if daily_time:
        schedule.every().day.at(daily_time).do(job_func)
        logger.info(f"Scheduled job daily at {daily_time}.")

    logger.info("Scheduler started. Press Ctrl+C to exit.")
    
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("Scheduler stopped by user.")
    except Exception as e:
        logger.error(f"Scheduler encountered an error: {e}")
