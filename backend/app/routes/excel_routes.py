"""
Routes for Excel generation endpoints.
"""

from app.controllers.excel_controller import excel_controller
from app.schemas.excel import ErrorResponse, GenerateExcelRequest, GenerateExcelResponse
from app.utils.file_utils import file_exists, get_file_path
from app.utils.logger import logger
from fastapi import APIRouter, HTTPException, status
from fastapi.responses import FileResponse

router = APIRouter(prefix="/api/v1", tags=["excel"])


@router.post(
    "/generate-excel",
    response_model=GenerateExcelResponse,
    responses={500: {"model": ErrorResponse, "description": "Internal server error"}},
)
async def generate_excel(request: GenerateExcelRequest) -> GenerateExcelResponse:
    """
    Generate an Excel file based on the provided topic.

    Args:
        request: GenerateExcelRequest with topic

    Returns:
        GenerateExcelResponse with file_id and download_url
    """
    return await excel_controller.generate_excel(request)


@router.get(
    "/download/{file_id}",
    responses={
        200: {"description": "Excel file download"},
        404: {"model": ErrorResponse, "description": "File not found"},
    },
)
async def download_excel(file_id: str):
    """
    Download a generated Excel file by file ID.

    Args:
        file_id: Unique identifier for the file

    Returns:
        FileResponse with the Excel file
    """
    logger.info(f"Download requested for file_id: {file_id}")

    if not file_exists(file_id):
        logger.warning(f"File not found: {file_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="File not found"
        )

    file_path = get_file_path(file_id)
    logger.info(f"File download started: {file_id}")

    return FileResponse(
        path=file_path,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename=f"generated_excel_{file_id}.xlsx",
    )
