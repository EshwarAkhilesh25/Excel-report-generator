"""
Schemas for Excel generation requests and responses.
"""

from typing import List, Optional

from pydantic import BaseModel, Field, validator


class ExcelRow(BaseModel):
    """Schema for a single row in the Excel file."""

    concept: str = Field(..., description="The concept or topic name")
    description: str = Field(..., description="Description of the concept")
    example: str = Field(..., description="Example of the concept")

    class Config:
        json_schema_extra = {
            "example": {
                "concept": "int",
                "description": "Stores integers",
                "example": "10",
            }
        }


class AIContentResponse(BaseModel):
    """Schema for AI-generated content response."""

    title: str = Field(..., description="Title of the content")
    rows: List[ExcelRow] = Field(..., description="List of rows for the Excel file")

    @validator("rows")
    def rows_not_empty(cls, v):
        if not v:
            raise ValueError("Rows cannot be empty")
        return v

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Python Data Types",
                "rows": [
                    {
                        "concept": "int",
                        "description": "Stores integers",
                        "example": "10",
                    },
                    {
                        "concept": "str",
                        "description": "Stores strings",
                        "example": "'hello'",
                    },
                ],
            }
        }


class GenerateExcelRequest(BaseModel):
    """Schema for Excel generation request."""

    topic: str = Field(
        ..., min_length=1, max_length=200, description="Topic to generate Excel for"
    )

    class Config:
        json_schema_extra = {"example": {"topic": "Python Data Types"}}


class GenerateExcelResponse(BaseModel):
    """Schema for Excel generation response."""

    file_id: str = Field(..., description="Unique identifier for the generated file")
    download_url: str = Field(..., description="URL to download the generated file")
    message: str = Field(
        default="Excel file generated successfully", description="Success message"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "file_id": "550e8400-e29b-41d4-a716-446655440000",
                "download_url": "/api/v1/download/550e8400-e29b-41d4-a716-446655440000",
                "message": "Excel file generated successfully",
            }
        }


class ErrorResponse(BaseModel):
    """Schema for error responses."""

    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(None, description="Detailed error information")

    class Config:
        json_schema_extra = {
            "example": {
                "error": "Generation failed",
                "detail": "AI service returned invalid response",
            }
        }
