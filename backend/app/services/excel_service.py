"""
Excel generation service using openpyxl.
"""

import re
from pathlib import Path

from app.schemas.excel import AIContentResponse
from app.utils.file_utils import ensure_generated_files_dir, get_file_path
from app.utils.logger import logger
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side


class ExcelService:
    """Service for generating Excel files from structured data."""

    def __init__(self):
        self.header_font = Font(bold=True, size=12, color="FFFFFF")
        self.header_fill = PatternFill(
            start_color="4472C4", end_color="4472C4", fill_type="solid"
        )
        self.header_alignment = Alignment(horizontal="center", vertical="center")
        self.cell_alignment = Alignment(
            horizontal="left", vertical="center", wrap_text=True
        )
        self.border = Border(
            left=Side(style="thin"),
            right=Side(style="thin"),
            top=Side(style="thin"),
            bottom=Side(style="thin"),
        )

    def _apply_header_style(self, cell):
        """Apply header styling to a cell."""
        cell.font = self.header_font
        cell.fill = self.header_fill
        cell.alignment = self.header_alignment
        cell.border = self.border

    def _apply_cell_style(self, cell):
        """Apply cell styling to a cell."""
        cell.alignment = self.cell_alignment
        cell.border = self.border

    def _sanitize_sheet_title(self, title: str) -> str:
        """Sanitize sheet title to remove invalid Excel characters."""
        # Excel sheet names cannot contain: \ / ? * [ ] :
        invalid_chars = r"[\\/?*[\]:]"
        sanitized = re.sub(invalid_chars, "", title)
        # Also limit to 31 characters max
        return sanitized[:31] if sanitized else "Sheet1"

    def _auto_adjust_column_widths(self, worksheet):
        """Auto-adjust column widths based on content."""
        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter

            for cell in column:
                try:
                    if cell.value:
                        max_length = max(max_length, len(str(cell.value)))
                except Exception:
                    pass

            # Add some padding
            adjusted_width = min(max_length + 4, 50)
            worksheet.column_dimensions[column_letter].width = adjusted_width

    def generate_excel(self, content: AIContentResponse, file_id: str) -> Path:
        """
        Generate an Excel file from structured content.

        Args:
            content: AIContentResponse with structured data
            file_id: Unique identifier for the file

        Returns:
            Path to the generated Excel file
        """
        logger.info(f"Excel generation started for file_id: {file_id}")

        try:
            # Ensure directory exists
            ensure_generated_files_dir()

            # Create workbook
            wb = Workbook()
            ws = wb.active
            ws.title = self._sanitize_sheet_title(content.title)

            # Define headers
            headers = ["Concept", "Description", "Example"]

            # Write headers
            for col_num, header in enumerate(headers, start=1):
                cell = ws.cell(row=1, column=col_num, value=header)
                self._apply_header_style(cell)

            # Write data rows
            for row_num, row_data in enumerate(content.rows, start=2):
                ws.cell(row=row_num, column=1, value=row_data.concept)
                ws.cell(row=row_num, column=2, value=row_data.description)
                ws.cell(row=row_num, column=3, value=row_data.example)

                # Apply styling to cells
                for col_num in range(1, 4):
                    cell = ws.cell(row=row_num, column=col_num)
                    self._apply_cell_style(cell)

            # Auto-adjust column widths
            self._auto_adjust_column_widths(ws)

            # Save file
            file_path = get_file_path(file_id)
            wb.save(file_path)

            logger.info(f"Excel generation completed for file_id: {file_id}")
            return file_path

        except Exception as e:
            logger.error(f"Error in Excel generation: {str(e)}")
            raise


# Global Excel service instance
excel_service = ExcelService()
