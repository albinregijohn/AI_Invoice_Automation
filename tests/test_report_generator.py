
import pandas as pd

from src.report_generator import generate_excel_report


def test_generate_excel_report(tmp_path):

    invoice_records = [
        {
            "Invoice Number": "INV-001",
            "Supplier": "ABC Technologies",
            "Total Amount": 11800,
            "Validation Status": "Valid"
        }
    ]

    output_path = tmp_path / "test_report.xlsx"

    generate_excel_report(
        invoice_records,
        output_path
    )

    assert output_path.exists()

    dataframe = pd.read_excel(output_path)

    assert len(dataframe) == 1
    assert dataframe.iloc[0]["Invoice Number"] == "INV-001"
