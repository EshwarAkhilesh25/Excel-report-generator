"""
AI service for generating structured content using various AI providers.
"""

import json
from typing import Optional

import google.generativeai as genai
from app.config import settings
from app.schemas.excel import AIContentResponse
from app.services.ai_provider_interface import AIProvider
from app.utils.logger import logger


class GeminiProvider(AIProvider):
    """Google Gemini AI provider."""

    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model
        genai.configure(api_key=api_key)

    def _build_prompt(self, topic: str) -> str:
        """Build the prompt for the AI model."""
        return f"""Generate a structured JSON response about the topic: "{topic}"

The response must follow this exact JSON structure:
{{
  "title": "A descriptive title for the topic",
  "rows": [
    {{
      "concept": "Name of the concept",
      "description": "Clear description of the concept",
      "example": "Practical example"
    }}
  ]
}}

Requirements:
- Generate 5-10 relevant concepts
- Each concept should have a clear description
- Each concept should have a practical example
- Return ONLY valid JSON, no additional text
- Ensure the JSON is properly formatted and parseable

Topic: {topic}"""

    async def generate_content(self, topic: str) -> AIContentResponse:
        """
        Generate structured content using Google Gemini API.

        Args:
            topic: Topic to generate content for

        Returns:
            AIContentResponse with structured data

        Raises:
            Exception: If API call fails or response is invalid
        """
        logger.info(f"AI generation started for topic: {topic}")

        try:
            prompt = self._build_prompt(topic)

            # Initialize the model
            model = genai.GenerativeModel(self.model)

            # Generate content
            response = model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=2000,
                ),
            )

            # Extract the content
            content = response.text

            # Clean the content to ensure it's valid JSON
            content = content.strip()
            if content.startswith("```json"):
                content = content[7:]
            if content.startswith("```"):
                content = content[3:]
            if content.endswith("```"):
                content = content[:-3]
            content = content.strip()

            # Parse JSON
            content_dict = json.loads(content)

            # Validate and create response
            ai_response = AIContentResponse(**content_dict)

            logger.info(f"AI generation completed for topic: {topic}")
            return ai_response

        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse AI response as JSON: {e}")
            raise Exception("AI response is not valid JSON")
        except KeyError as e:
            logger.error(f"Missing expected field in AI response: {e}")
            raise Exception(f"AI response missing field: {e}")
        except Exception as e:
            logger.error(f"Error in AI generation: {str(e)}")
            raise

    async def close(self):
        """Close the provider connection."""
        pass


class AIService:
    """Service for AI content generation with provider abstraction."""

    def __init__(self):
        self.provider: Optional[AIProvider] = None
        self._initialize_provider()

    def _initialize_provider(self):
        """Initialize the AI provider based on configuration."""
        provider_type = settings.ai_provider.lower()

        if provider_type == "mock":
            from app.services.mock_provider import MockAIProvider

            self.provider = MockAIProvider()
        elif provider_type == "gemini":
            self.provider = GeminiProvider(
                api_key=settings.gemini_api_key, model=settings.ai_model
            )
        else:
            raise ValueError(f"Unsupported AI provider: {provider_type}")

    async def generate_content(self, topic: str) -> AIContentResponse:
        """
        Generate structured content for a topic.

        Args:
            topic: Topic to generate content for

        Returns:
            AIContentResponse with structured data
        """
        if not self.provider:
            raise Exception("AI provider not initialized")

        return await self.provider.generate_content(topic)

    async def close(self):
        """Close the provider connection."""
        if self.provider and hasattr(self.provider, "close"):
            await self.provider.close()


# Global AI service instance (lazy-loaded)
ai_service = None


def get_ai_service():
    """Get or create the AI service instance."""
    global ai_service
    if ai_service is None:
        ai_service = AIService()
    return ai_service
