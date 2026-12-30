
import pandas as pd
from pathlib import Path
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.utils import get_column_letter


def generate_excel_report(invoice_records, output_path):

    dataframe = pd.DataFrame(invoice_records)

    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Generate Excel file
    dataframe.to_excel(
        output_path,
        index=False,
        sheet_name="Invoice Report"
    )

    # Open workbook for formatting
    from openpyxl import load_workbook

    workbook = load_workbook(output_path)
    worksheet = workbook["Invoice Report"]

    # Header formatting
    header_fill = PatternFill(
        start_color="1F4E78",
        end_color="1F4E78",
        fill_type="solid"
    )

    header_font = Font(
        bold=True,
        color="FFFFFF",
        size=11
    )

    # Cell border
    thin_border = Border(
        left=Side(style="thin", color="D9E2F3"),
        right=Side(style="thin", color="D9E2F3"),
        top=Side(style="thin", color="D9E2F3"),
        bottom=Side(style="thin", color="D9E2F3")
    )

    # Format header row
    for cell in worksheet[1]:

        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(
            horizontal="center",
            vertical="center"
        )
        cell.border = thin_border

    # Format data rows
    for row in worksheet.iter_rows(min_row=2):

        for cell in row:

            cell.border = thin_border

            cell.alignment = Alignment(
                vertical="center"
            )

        # Highlight validation status
        status_cell = row[
            dataframe.columns.get_loc("Validation Status")
        ]

        if status_cell.value == "Valid":

            status_cell.fill = PatternFill(
                start_color="C6EFCE",
                end_color="C6EFCE",
                fill_type="solid"
            )

            status_cell.font = Font(color="006100", bold=True)

        elif status_cell.value == "Invalid":

            status_cell.fill = PatternFill(
                start_color="FFC7CE",
                end_color="FFC7CE",
                fill_type="solid"
            )

            status_cell.font = Font(color="9C0006", bold=True)

    # Automatic column widths
    for column_cells in worksheet.columns:

        max_length = 0

        column_letter = get_column_letter(
            column_cells[0].column
        )

        for cell in column_cells:

            if cell.value is not None:

                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        worksheet.column_dimensions[column_letter].width = min(
            max_length + 4,
            45
        )

    # Freeze header row
    worksheet.freeze_panes = "A2"

    # Enable filters
    worksheet.auto_filter.ref = worksheet.dimensions

    # Save formatted workbook
    workbook.save(output_path)

    print("\nProfessional Excel report generated!")
    print("Saved at:", output_path)
