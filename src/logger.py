import logging
import os
from datetime import datetime

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
logs_dir = os.path.join(script_dir, "logs")
os.makedirs(logs_dir, exist_ok=True)

Log_file_name = f"log_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"
Log_file_path = os.path.join(logs_dir, Log_file_name)

# Configure logging with file output only
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# File handler
file_handler = logging.FileHandler(Log_file_path)
file_handler.setLevel(logging.INFO)

# Formatter
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)

# Add file handler only
logger.addHandler(file_handler)

if __name__ == "__main__":
    logging.info("logging has started")
    logging.info(f"Log file created at: {Log_file_path}")
    print(f"✓ Log file saved at: {Log_file_path}")
