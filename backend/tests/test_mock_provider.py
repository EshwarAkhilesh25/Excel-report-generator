"""
Unit tests for MockAIProvider.
"""
import pytest
import json
import tempfile
import shutil
from pathlib import Path
from app.services.mock_provider import MockAIProvider
from app.schemas.excel import AIContentResponse


class TestMockAIProvider:
    """Test suite for MockAIProvider."""
    
    @pytest.fixture
    def temp_mock_dir(self):
        """Create a temporary mock data directory for testing."""
        temp_dir = tempfile.mkdtemp()
        yield temp_dir
        shutil.rmtree(temp_dir)
    
    @pytest.fixture
    def sample_data(self):
        """Sample data for testing."""
        return {
            "title": "Test Topic",
            "rows": [
                {
                    "concept": "Concept 1",
                    "description": "Description 1",
                    "example": "Example 1"
                },
                {
                    "concept": "Concept 2",
                    "description": "Description 2",
                    "example": "Example 2"
                }
            ]
        }
    
    @pytest.fixture
    def provider(self, temp_mock_dir):
        """Create a MockAIProvider instance with temp directory."""
        return MockAIProvider(mock_data_dir=temp_mock_dir)
    
    def test_normalize_topic(self, provider):
        """Test topic normalization."""
        assert provider._normalize_topic("Python Data Types") == "python_data_types"
        assert provider._normalize_topic("OAuth 2.0 Flow") == "oauth_2_flow"
        assert provider._normalize_topic("Cloud Computing") == "cloud_computing"
        assert provider._normalize_topic("RAG Models") == "rag_models"
        assert provider._normalize_topic("Java Data Types") == "java_data_types"
    
    def test_normalize_topic_special_chars(self, provider):
        """Test topic normalization with special characters."""
        assert provider._normalize_topic("C# Programming") == "c_programming"
        assert provider._normalize_topic("C++ Basics") == "c_basics"
        assert provider._normalize_topic("Node.js") == "node_js"
        assert provider._normalize_topic("REST API") == "rest_api"
    
    def test_load_existing_json_file(self, temp_mock_dir, sample_data):
        """Test loading an existing JSON file."""
        # Create a test JSON file
        test_file = Path(temp_mock_dir) / "test_topic.json"
        with open(test_file, 'w') as f:
            json.dump(sample_data, f)
        
        provider = MockAIProvider(mock_data_dir=temp_mock_dir)
        loaded_data = provider._load_json_file("test_topic")
        
        assert loaded_data is not None
        assert loaded_data["title"] == "Test Topic"
        assert len(loaded_data["rows"]) == 2
    
    def test_load_nonexistent_json_file(self, provider):
        """Test loading a non-existent JSON file."""
        loaded_data = provider._load_json_file("nonexistent_topic")
        assert loaded_data is None
    
    def test_load_invalid_json_file(self, temp_mock_dir):
        """Test loading an invalid JSON file."""
        # Create an invalid JSON file
        test_file = Path(temp_mock_dir) / "invalid.json"
        with open(test_file, 'w') as f:
            f.write("{ invalid json }")
        
        provider = MockAIProvider(mock_data_dir=temp_mock_dir)
        loaded_data = provider._load_json_file("invalid")
        assert loaded_data is None
    
    def test_generate_default_content(self, provider):
        """Test generating default content for unknown topics."""
        default_content = provider._generate_default_content("Test Topic")
        
        assert default_content["title"] == "Test Topic"
        assert len(default_content["rows"]) == 5
        assert default_content["rows"][0]["concept"] == "Overview"
        assert default_content["rows"][1]["concept"] == "Key Components"
    
    async def test_generate_content_existing_dataset(self, temp_mock_dir, sample_data):
        """Test generating content from an existing dataset."""
        # Create a test JSON file
        test_file = Path(temp_mock_dir) / "python_data_types.json"
        with open(test_file, 'w') as f:
            json.dump(sample_data, f)
        
        provider = MockAIProvider(mock_data_dir=temp_mock_dir)
        response = await provider.generate_content("Python Data Types")
        
        assert isinstance(response, AIContentResponse)
        assert response.title == "Test Topic"
        assert len(response.rows) == 2
    
    async def test_generate_content_unknown_topic_with_default_template(self, temp_mock_dir):
        """Test generating content for unknown topic with default template."""
        # Create default template
        default_data = {
            "title": "Default Template",
            "rows": [
                {
                    "concept": "Default Concept",
                    "description": "Default Description",
                    "example": "Default Example"
                }
            ]
        }
        test_file = Path(temp_mock_dir) / "default_template.json"
        with open(test_file, 'w') as f:
            json.dump(default_data, f)
        
        provider = MockAIProvider(mock_data_dir=temp_mock_dir)
        response = await provider.generate_content("Unknown Topic")
        
        assert isinstance(response, AIContentResponse)
        assert response.title == "Unknown Topic"
        assert len(response.rows) == 1
    
    async def test_generate_content_unknown_topic_without_default_template(self, provider):
        """Test generating content for unknown topic without default template."""
        response = await provider.generate_content("Completely New Topic")
        
        assert isinstance(response, AIContentResponse)
        assert response.title == "Completely New Topic"
        assert len(response.rows) == 5
        assert response.rows[0]["concept"] == "Overview"
    
    async def test_generate_content_empty_dataset(self, temp_mock_dir):
        """Test generating content from an empty dataset."""
        # Create an empty dataset
        empty_data = {
            "title": "Empty Topic",
            "rows": []
        }
        test_file = Path(temp_mock_dir) / "empty_topic.json"
        with open(test_file, 'w') as f:
            json.dump(empty_data, f)
        
        provider = MockAIProvider(mock_data_dir=temp_mock_dir)
        response = await provider.generate_content("Empty Topic")
        
        assert isinstance(response, AIContentResponse)
        assert response.title == "Empty Topic"
        assert len(response.rows) == 0
    
    async def test_generate_content_invalid_dataset_structure(self, temp_mock_dir):
        """Test generating content from a dataset with invalid structure."""
        # Create a dataset with missing required fields
        invalid_data = {
            "title": "Invalid Topic",
            "rows": [
                {
                    "concept": "Only Concept"
                    # Missing description and example
                }
            ]
        }
        test_file = Path(temp_mock_dir) / "invalid_topic.json"
        with open(test_file, 'w') as f:
            json.dump(invalid_data, f)
        
        provider = MockAIProvider(mock_data_dir=temp_mock_dir)
        
        # Should raise an exception due to invalid structure
        with pytest.raises(Exception):
            await provider.generate_content("Invalid Topic")
    
    async def test_generate_content_case_insensitive(self, temp_mock_dir, sample_data):
        """Test that topic matching is case-insensitive."""
        # Create a test JSON file
        test_file = Path(temp_mock_dir) / "test_topic.json"
        with open(test_file, 'w') as f:
            json.dump(sample_data, f)
        
        provider = MockAIProvider(mock_data_dir=temp_mock_dir)
        
        # Try different case variations
        response1 = await provider.generate_content("Test Topic")
        response2 = await provider.generate_content("test topic")
        response3 = await provider.generate_content("TEST TOPIC")
        
        assert response1.title == "Test Topic"
        assert response2.title == "Test Topic"
        assert response3.title == "Test Topic"
    
    async def test_close(self, provider):
        """Test that close method works without errors."""
        await provider.close()
        # Should not raise any exceptions
    
    async def test_generate_content_with_special_characters_in_topic(self, provider):
        """Test generating content with special characters in topic."""
        response = await provider.generate_content("C# Programming Basics")
        
        assert isinstance(response, AIContentResponse)
        # Should normalize to c_programming_basics and use default content
        assert len(response.rows) == 5
