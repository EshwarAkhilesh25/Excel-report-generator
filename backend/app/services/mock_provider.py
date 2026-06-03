"""
Mock AI Provider for generating structured content from JSON files.
"""

import json
import re
from pathlib import Path
from typing import Optional

from app.schemas.excel import AIContentResponse
from app.services.ai_provider_interface import AIProvider
from app.utils.logger import logger


class MockAIProvider(AIProvider):
    """Mock AI provider that loads data from JSON files."""

    def __init__(self, mock_data_dir: str = "mock_data"):
        self.mock_data_dir = Path(mock_data_dir)
        if not self.mock_data_dir.exists():
            self.mock_data_dir = Path(__file__).parent.parent.parent / mock_data_dir
        logger.info(
            f"MockAIProvider initialized with data directory: {self.mock_data_dir}"
        )

    def _normalize_topic(self, topic: str) -> str:
        """
        Normalize topic to filename format.

        Args:
            topic: User-provided topic string

        Returns:
            Normalized filename (lowercase, underscores, no special chars)
        """
        # Convert to lowercase
        normalized = topic.lower()
        # Replace spaces and special characters with underscores
        # Keep alphanumeric and underscores only
        normalized = re.sub(r"[^a-z0-9_]", "_", normalized)
        # Remove leading/trailing underscores
        normalized = normalized.strip("_")
        # If empty after normalization, use a default
        if not normalized:
            normalized = "unknown_topic"
        return normalized

    def _find_matching_file(self, topic: str) -> Optional[str]:
        """
        Find a matching JSON file for the given topic using fuzzy matching.

        Args:
            topic: User-provided topic string

        Returns:
            Filename of matching JSON file, or None if not found
        """
        # Get all available JSON files
        json_files = list(self.mock_data_dir.glob("*.json"))
        available_files = [f.stem for f in json_files]

        # Normalize the topic
        normalized = self._normalize_topic(topic)

        # Try exact match first
        if normalized in available_files:
            return normalized + ".json"

        # Try with spaces instead of underscores
        with_spaces = normalized.replace("_", " ")
        if with_spaces in available_files:
            return with_spaces + ".json"

        # Try removing extra underscores (e.g., "pythondata_types" ->
        # "python_data_types")
        # This handles cases like "pythondata types" -> "pythondata_types" ->
        # should match "python_data_types"
        for filename in available_files:
            # Check if normalized is a substring of filename (ignoring underscores)
            norm_no_underscore = normalized.replace("_", "")
            file_no_underscore = filename.replace("_", "")
            if (
                norm_no_underscore in file_no_underscore
                or file_no_underscore in norm_no_underscore
            ):
                return filename + ".json"

        # Try case-insensitive partial match
        for filename in available_files:
            if normalized.replace("_", "") in filename.replace("_", ""):
                return filename + ".json"

        return None

    def _load_json_file(self, filename: str) -> Optional[dict]:
        """
        Load JSON file from mock_data directory.

        Args:
            filename: Name of the JSON file to load

        Returns:
            Parsed JSON data or None if file doesn't exist
        """
        file_path = self.mock_data_dir / f"{filename}.json"

        if not file_path.exists():
            logger.info(f"Mock data file not found: {file_path}")
            return None

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            logger.info(f"Successfully loaded mock data from: {file_path}")
            return data
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON file {file_path}: {e}")
            return None
        except Exception as e:
            logger.error(f"Error loading file {file_path}: {e}")
            return None

    def _generate_default_content(self, topic: str) -> dict:
        """
        Generate topic-aware fallback content for unknown topics.

        Args:
            topic: The topic name

        Returns:
            Topic-aware structured content
        """
        # Generate topic-specific concepts
        concepts = [
            f"{topic} Overview",
            "Key Concepts",
            "Core Components",
            "Applications",
            "Best Practices",
            "Common Challenges",
            "Future Trends",
            "Related Technologies",
        ]

        rows = []
        for i, concept in enumerate(concepts):
            # Generate description based on concept
            if "overview" in concept.lower():
                description = (
                    f"A comprehensive introduction to {topic}, "
                    f"covering its fundamental principles and significance"
                )
                example = f"Understanding the basic concepts and importance of {topic}"
            elif "key concepts" in concept.lower():
                description = (
                    f"The fundamental building blocks and essential concepts of {topic}"
                )
                example = f"Key terminology and foundational elements of {topic}"
            elif "core components" in concept.lower():
                description = f"The main elements and components that make up {topic}"
                example = f"Primary building blocks of {topic}"
            elif "applications" in concept.lower():
                description = (
                    f"Real-world applications and use cases where {topic} is applied"
                )
                example = f"Industry examples of {topic} in action"
            elif "best practices" in concept.lower():
                description = (
                    f"Recommended approaches and guidelines for working with {topic}"
                )
                example = f"Optimal methods and standards for {topic}"
            elif "challenges" in concept.lower():
                description = (
                    f"Common obstacles and difficulties encountered when working "
                    f"with {topic}"
                )
                example = f"Typical issues and their solutions in {topic}"
            elif "future trends" in concept.lower():
                description = f"Emerging developments and future directions for {topic}"
                example = f"Upcoming innovations and evolution of {topic}"
            elif "related technologies" in concept.lower():
                description = (
                    f"Technologies and tools that complement or work with {topic}"
                )
                example = f"Ecosystem and integration options for {topic}"
            else:
                description = f"Additional information about {topic}"
                example = f"Further details regarding {topic}"

            rows.append(
                {"concept": concept, "description": description, "example": example}
            )

        return {"title": topic, "rows": rows}

    async def generate_content(self, topic: str) -> AIContentResponse:
        """
        Generate structured content from mock data files.

        Args:
            topic: Topic to generate content for

        Returns:
            AIContentResponse with structured data
        """
        logger.info(f"MockAIProvider generating content for topic: {topic}")

        # Try to find matching JSON file using fuzzy matching
        matching_file = self._find_matching_file(topic)

        if matching_file:
            logger.info(f"Found matching file: {matching_file}")
            data = self._load_json_file(matching_file.replace(".json", ""))
        else:
            logger.info(f"No matching file found for '{topic}', using default template")
            data = self._load_json_file("default_template")

        # If default template not found, generate dynamic default
        if data is None:
            logger.warning("Default template not found, generating dynamic content")
            data = self._generate_default_content(topic)

        # Update title if using default/dynamic template
        if data and (
            "default_template" in str(data) or data.get("title") == "Default Template"
        ):
            data["title"] = topic
            logger.info(f"Updated title to topic: {topic}")

        # Validate and create response
        try:
            ai_response = AIContentResponse(**data)
            logger.info(f"MockAIProvider successfully generated content for: {topic}")
            return ai_response
        except Exception as e:
            logger.error(f"Failed to create AIContentResponse from mock data: {e}")
            logger.error(f"Data: {data}")
            # If validation fails, generate dynamic content as fallback
            logger.info("Validation failed, generating dynamic content as fallback")
            data = self._generate_default_content(topic)
            ai_response = AIContentResponse(**data)
            return ai_response

    async def close(self):
        """Close the provider connection (no-op for mock provider)."""
        pass
