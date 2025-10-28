import logging
import os
from datetime import datetime

from config import LOG_DIR


def setup_logger():
    """Setup logging configuration"""
    
    # Create log filename with current date
    log_filename = os.path.join(LOG_DIR, f'bot_{datetime.now().strftime("%Y%m%d")}.log')
    
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_filename, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    
    # Set specific log levels for external libraries
    logging.getLogger('aiogram').setLevel(logging.WARNING)
    logging.getLogger('yt_dlp').setLevel(logging.WARNING)
    
    logger = logging.getLogger(__name__)
    logger.info("Logger initialized successfully")