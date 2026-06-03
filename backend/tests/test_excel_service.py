"""
Tests for Excel service.
"""
import pytest
from pathlib import Path
from app.services.excel_service import excel_service
from app.schemas.excel import AIContentResponse, ExcelRow


def test_generate_excel(tmp_path):
    """Test Excel file generation."""
    # Create test content
    content = AIContentResponse(
        title="Test Topic",
        rows=[
            ExcelRow(
                concept="int",
                description="Integer type",
                example="42"
            ),
            ExcelRow(
                concept="str",
                description="String type",
                example="'hello'"
            )
        ]
    )
    
    # Generate Excel
    file_id = "test-file-id"
    file_path = excel_service.generate_excel(content, file_id)
    
    # Verify file exists
    assert file_path.exists()
    assert file_path.suffix == ".xlsx"
    
    # Clean up
    file_path.unlink()
