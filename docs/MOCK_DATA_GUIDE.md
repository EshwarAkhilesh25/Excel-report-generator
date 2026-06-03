# Mock Data Guide

This guide explains how to use and extend the mock data provider for the AI Excel Generator.

## Overview

The mock data provider allows the application to run without external AI APIs by loading structured data from JSON files. This is useful for:
- Testing without API costs
- Demonstrations and evaluations
- Offline operation
- Custom content generation

## How It Works

1. **Topic Normalization**: When a user enters a topic, it's normalized to a filename format:
   - Converted to lowercase
   - Spaces and special characters replaced with underscores
   - Example: "Python Data Types" → `python_data_types.json`

2. **Dynamic Loading**: The system searches the `backend/mock_data/` directory for a matching JSON file.

3. **Fallback Behavior**: If no matching file is found, the system uses `default_template.json` or generates dynamic placeholder content.

## JSON Schema

Each mock data file must follow this structure:

```json
{
  "title": "Topic Title",
  "rows": [
    {
      "concept": "Concept Name",
      "description": "Clear description of the concept",
      "example": "Practical example"
    }
  ]
}
```

### Required Fields

- **title** (string): The title of the topic
- **rows** (array): Array of row objects
  - **concept** (string): Name of the concept
  - **description** (string): Clear description
  - **example** (string): Practical example

## Naming Conventions

JSON files should be named using the normalized topic format:
- Lowercase
- Underscores instead of spaces
- No special characters

**Examples:**
- `python_data_types.json`
- `oauth_2_flow.json`
- `cloud_computing.json`
- `rag_models.json`

## Adding New Datasets

To add a new dataset:

1. Create a new JSON file in `backend/mock_data/`
2. Follow the naming convention (lowercase, underscores)
3. Use the required JSON schema
4. Include 8-15 rows for comprehensive coverage
5. Restart the backend server

**Example: Adding "Machine Learning"**

Create `backend/mock_data/machine_learning.json`:

```json
{
  "title": "Machine Learning",
  "rows": [
    {
      "concept": "Supervised Learning",
      "description": "Learning from labeled data to make predictions",
      "example": "Email spam classification"
    },
    {
      "concept": "Unsupervised Learning",
      "description": "Finding patterns in unlabeled data",
      "example": "Customer segmentation"
    },
    {
      "concept": "Neural Networks",
      "description": "Computational models inspired by biological neural networks",
      "example": "Image recognition"
    }
  ]
}
```

Now users can enter "Machine Learning" and get this data immediately.

## Default Template

The `default_template.json` file provides fallback content for unknown topics. It includes generic placeholders that work for any topic:

```json
{
  "title": "Default Template",
  "rows": [
    {
      "concept": "Overview",
      "description": "Introduction to the topic",
      "example": "General Example"
    },
    {
      "concept": "Key Components",
      "description": "Important elements of the topic",
      "example": "Sample Use Case"
    }
  ]
}
```

When an unknown topic is entered, the system:
1. Tries to load the matching JSON file
2. Falls back to `default_template.json`
3. If that fails, generates dynamic content with the topic name

## Configuration

To use mock mode, set the environment variable in `backend/.env`:

```env
AI_PROVIDER=mock
```

To switch back to Gemini API:

```env
AI_PROVIDER=gemini
GEMINI_API_KEY=your_api_key_here
```

## Example Datasets

The following datasets are included by default:

1. **python_data_types.json** - Python programming data types
2. **java_data_types.json** - Java programming data types
3. **oauth_2_flow.json** - OAuth 2.0 authentication flow
4. **cloud_computing.json** - Cloud computing service models
5. **rag_models.json** - Retrieval Augmented Generation concepts
6. **rest_api_concepts.json** - REST API design principles
7. **microservices_architecture.json** - Microservices patterns
8. **database_normalization.json** - Database normalization concepts

## Testing

Test your mock data by:

1. Add your JSON file to `backend/mock_data/`
2. Restart the backend server
3. Enter the topic in the frontend
4. Verify the Excel file is generated correctly

## Best Practices

- **Keep descriptions concise**: 1-2 sentences maximum
- **Use practical examples**: Real-world use cases
- **Maintain consistency**: Follow the same structure across files
- **Validate JSON**: Ensure files are valid JSON before deployment
- **Use meaningful concepts**: Clear, descriptive concept names

## Troubleshooting

**File not loading:**
- Check the filename matches the normalized topic
- Verify the file is in the correct directory (`backend/mock_data/`)
- Ensure JSON is valid (use a JSON validator)

**Excel generation fails:**
- Verify all required fields are present
- Check that rows is an array
- Ensure all string values are properly quoted

**Topic not matching:**
- Check the normalization logic (lowercase, underscores)
- Try entering the topic exactly as the filename (with underscores)
- Check server logs for the normalized filename

## Advanced Usage

### Dynamic Content Generation

For topics without a specific JSON file, the system automatically generates structured content using the topic name. This ensures any topic works without requiring a pre-built dataset.

### Custom Default Template

You can customize `default_template.json` to provide different fallback content for unknown topics. Just modify the rows to match your preferred structure.

### Multiple Language Support

To support multiple languages, create separate JSON files with language suffixes:
- `python_data_types_en.json`
- `python_data_types_es.json`

Then modify the MockAIProvider to handle language selection based on user preference.
