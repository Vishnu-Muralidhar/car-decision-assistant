import logging
import sys
from app.core.config import settings

def setup_logging() -> None:
    """
    Set up the application wide logging configuration based on settings.
    """
    log_level_str = settings.LOG_LEVEL.upper()
    log_level = getattr(logging, log_level_str, logging.INFO)

    logging.basicConfig(
        level=log_level,
        format="%(asctime)s [%(levelname)s] %(name)s - %(filename)s:%(lineno)d - %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout)
        ],
        force=True  # Override default basicConfig if already configured
    )
    
    logger = logging.getLogger(__name__)
    logger.info(f"Logging initialized with level: {log_level_str}")
