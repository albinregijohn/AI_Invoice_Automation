
import logging
from pathlib import Path

# Create logs folder
log_folder = Path("logs")
log_folder.mkdir(exist_ok=True)

# Configure logging
logging.basicConfig(
    filename=log_folder / "invoice_processing.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
    force=True
)

logger = logging.getLogger(__name__)
