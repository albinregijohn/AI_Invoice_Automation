
from pathlib import Path
from src.pdf_reader import read_pdf


def test_read_pdf():

    pdf_path = Path("invoices/input/sample_invoice.pdf")

    result = read_pdf(pdf_path)

    assert result is not None
    assert len(result) > 0
    assert "Invoice" in result
