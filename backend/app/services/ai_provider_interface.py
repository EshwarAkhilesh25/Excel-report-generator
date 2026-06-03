"""
AI Provider Interface - Abstract base class for AI providers.
"""

from abc import ABC, abstractmethod

from app.schemas.excel import AIContentResponse


class AIProvider(ABC):
    """Abstract base class for AI providers."""

    @abstractmethod
    async def generate_content(self, topic: str) -> AIContentResponse:
        """Generate structured content for a given topic."""
        pass
