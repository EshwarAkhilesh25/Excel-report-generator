"""
Tests for schemas.
"""
import pytest
from pydantic import ValidationError
from app.schemas.excel import ExcelRow, AIContentResponse, GenerateExcelRequest, GenerateExcelResponse


def test_excel_row_valid():
    """Test valid ExcelRow creation."""
    row = ExcelRow(
        concept="int",
        description="Integer type",
        example="42"
    )
    assert row.concept == "int"
    assert row.description == "Integer type"
    assert row.example == "42"


def test_excel_row_missing_field():
    """Test ExcelRow with missing field."""
    with pytest.raises(ValidationError):
        ExcelRow(
            concept="int",
            description="Integer type"
            # Missing example
        )


def test_ai_content_response_valid():
    """Test valid AIContentResponse."""
    response = AIContentResponse(
        title="Python Data Types",
        rows=[
            ExcelRow(
                concept="int",
                description="Integer type",
                example="42"
            )
        ]
    )
    assert response.title == "Python Data Types"
    assert len(response.rows) == 1


def test_ai_content_response_empty_rows():
    """Test AIContentResponse with empty rows."""
    with pytest.raises(ValidationError):
        AIContentResponse(
            title="Python Data Types",
            rows=[]
        )


def test_generate_excel_request_valid():
    """Test valid GenerateExcelRequest."""
    request = GenerateExcelRequest(topic="Python Data Types")
    assert request.topic == "Python Data Types"


def test_generate_excel_request_empty_topic():
    """Test GenerateExcelRequest with empty topic."""
    with pytest.raises(ValidationError):
        GenerateExcelRequest(topic="")


def test_generate_excel_request_too_long():
    """Test GenerateExcelRequest with topic too long."""
    with pytest.raises(ValidationError):
        GenerateExcelRequest(topic="a" * 201)


def test_generate_excel_response_valid():
    """Test valid GenerateExcelResponse."""
    response = GenerateExcelResponse(
        file_id="123",
        download_url="/api/v1/download/123"
    )
    assert response.file_id == "123"
    assert response.download_url == "/api/v1/download/123"
