
import pymupdf
from src.logger_config import logger


def read_pdf(pdf_path):

    try:

        logger.info(f"Opening PDF: {pdf_path}")

        document = pymupdf.open(pdf_path)

        invoice_text = ""

        for page in document:
            invoice_text += page.get_text() + "\n"

        document.close()

        logger.info(f"Successfully read PDF: {pdf_path}")

        return invoice_text

    except Exception as error:

        logger.error(f"Failed to read PDF {pdf_path}: {error}")

        return None
