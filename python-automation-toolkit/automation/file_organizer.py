import os
import shutil
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

def organize_files(base_directory):
    """
    Organizes files in the specified directory into subdirectories based on their file extensions.
    Skips directories and handles errors gracefully.
    """
    base_path = Path(base_directory)
    
    if not base_path.exists():
        logger.error(f"Directory not found: {base_directory}")
        return

    logger.info(f"Starting file organization in {base_directory}")

    try:
        # Iterate over all items in the directory
        for item in base_path.iterdir():
            if item.is_dir():
                continue  # Skip directories

            # Get file extension (without dot)
            file_extension = item.suffix.lstrip('.').lower()
            
            if not file_extension:
                file_extension = "no_extension"

            # Create target directory path
            target_dir = base_path / file_extension
            
            try:
                target_dir.mkdir(exist_ok=True)
                
                # Construct destination path
                destination = target_dir / item.name
                
                # Move file
                shutil.move(str(item), str(destination))
                logger.info(f"Moved {item.name} to {target_dir}")
                
            except OSError as e:
                logger.error(f"Error moving file {item.name}: {e}")
            except Exception as e:
                logger.error(f"Unexpected error with file {item.name}: {e}")

    except Exception as e:
        logger.error(f"Critical error during file organization: {e}")
