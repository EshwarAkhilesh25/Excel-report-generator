"""
Controller for Excel generation operations.
"""

from app.schemas.excel import GenerateExcelRequest, GenerateExcelResponse
from app.services.excel_service import excel_service
from app.utils.file_utils import generate_file_id
from app.utils.logger import logger
from fastapi import HTTPException, status


class ExcelController:
    """Controller for Excel generation endpoints."""

    async def generate_excel(
        self, request: GenerateExcelRequest
    ) -> GenerateExcelResponse:
        """
        Generate an Excel file based on the provided topic.

        Args:
            request: GenerateExcelRequest with topic

        Returns:
            GenerateExcelResponse with file_id and download_url
        """
        logger.info(f"Request received to generate Excel for topic: {request.topic}")

        try:
            # Generate content using AI
            from app.services.ai_service import get_ai_service

            logger.info("AI generation started")
            ai_service = get_ai_service()
            content = await ai_service.generate_content(request.topic)
            logger.info("AI generation completed")

            # Generate Excel file
            logger.info("Excel generation started")
            file_id = generate_file_id()
            excel_service.generate_excel(content, file_id)
            logger.info("Excel generation completed")

            # Build response
            response = GenerateExcelResponse(
                file_id=file_id,
                download_url=f"/api/v1/download/{file_id}",
                message="Excel file generated successfully",
            )

            return response

        except Exception as e:
            logger.error(f"Error in generate_excel: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to generate Excel file: {str(e)}",
            )


excel_controller = ExcelController()
