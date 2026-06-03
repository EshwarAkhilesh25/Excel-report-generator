# AI Excel Generator

A full-stack application that generates Excel (.xlsx) files from user-provided topics using AI-powered content generation.

## Features

- **Mock Data Provider**: Pre-built datasets for common topics with dynamic fallback for unknown topics
- **Excel File Generation**: Creates formatted Excel files with auto-adjusted column widths
- **Modern React Frontend**: Clean, responsive UI with loading states and error handling
- **FastAPI Backend**: High-performance Python backend with clean architecture
- **Service Abstraction**: Easy to swap AI providers (mock, Gemini, OpenAI)
- **Comprehensive Logging**: Detailed logging for debugging and monitoring
- **CI/CD Pipeline**: GitHub Actions workflow for automated testing and building

## Tech Stack

### Backend
- **Framework**: FastAPI
- **Python Version**: 3.11+
- **Excel Generation**: openpyxl
- **AI Integration**: Mock Data Provider (default), Gemini API (optional)
- **Validation**: Pydantic
- **Configuration**: python-dotenv, pydantic-settings

### Frontend
- **Framework**: React 18
- **Build Tool**: Vite
- **HTTP Client**: Axios
- **Styling**: CSS with modern design

### DevOps
- **CI/CD**: GitHub Actions
- **Linting**: Black, Flake8, ESLint
- **Testing**: Pytest

## Project Structure

```
ai-report-generator/
├── backend/
│   ├── app/
│   │   ├── controllers/       # Request handlers
│   │   │   └── excel_controller.py
│   │   ├── middleware/        # Custom middleware
│   │   │   └── auth_middleware.py
│   │   ├── routes/           # API route definitions
│   │   │   └── excel_routes.py
│   │   ├── schemas/          # Pydantic models
│   │   │   └── excel.py
│   │   ├── services/         # Business logic
│   │   │   ├── ai_service.py
│   │   │   └── excel_service.py
│   │   ├── utils/            # Utility functions
│   │   │   ├── file_utils.py
│   │   │   └── logger.py
│   │   ├── config.py         # Application configuration
│   │   └── main.py           # FastAPI app entry point
│   ├── tests/                # Backend tests
│   │   ├── test_excel_service.py
│   │   └── test_schemas.py
│   ├── generated_files/      # Generated Excel files
│   ├── logs/                 # Application logs
│   ├── requirements.txt      # Python dependencies
│   └── .env.example          # Environment variables template
├── frontend/
│   ├── src/
│   │   ├── components/       # React components
│   │   ├── pages/            # Page components
│   │   │   └── ExcelGenerator.jsx
│   │   ├── services/         # API service layer
│   │   │   └── api.js
│   │   ├── App.jsx           # Root component
│   │   ├── main.jsx          # Entry point
│   │   └── index.css         # Global styles
│   ├── package.json          # Node dependencies
│   ├── vite.config.js        # Vite configuration
│   └── .env.example          # Environment variables template
├── .github/
│   └── workflows/
│       └── ci-cd.yml         # CI/CD pipeline
└── README.md
```

## Architecture Diagram

```mermaid
graph TB
    subgraph Frontend
        UI[React UI]
        API[API Service]
    end
    
    subgraph Backend
        Router[FastAPI Router]
        Controller[Excel Controller]
        AIService[AI Service]
        ExcelService[Excel Service]
    end
    
    subgraph External
        MockData[Mock Data Provider]
        FileStorage[File Storage]
    end
    
    UI --> API
    API --> Router
    Router --> Controller
    Controller --> AIService
    Controller --> ExcelService
    AIService --> MockData
    ExcelService --> FileStorage
```

## Setup Instructions

### Prerequisites

- Python 3.11 or higher
- Node.js 18 or higher
- npm or yarn
- No API keys required for mock mode (default)

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create environment file:
```bash
cp .env.example .env
```

5. Configure environment variables in `.env`:
```env
AI_PROVIDER=mock
# Optional: For Gemini API
# GEMINI_API_KEY=your-gemini-api-key
# AI_MODEL=gemini-2.5-flash
```

6. Run the backend server:
```bash
python -m uvicorn app.main:app --reload
```

The backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create environment file:
```bash
cp .env.example .env
```

4. Configure environment variables in `.env`:
```env
VITE_API_BASE_URL=http://localhost:8000
```

5. Run the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

## API Documentation

### Generate Excel

**Endpoint**: `POST /api/v1/generate-excel`

**Request Body**:
```json
{
  "topic": "Python Data Types"
}
```

**Response**:
```json
{
  "file_id": "550e8400-e29b-41d4-a716-446655440000",
  "download_url": "/api/v1/download/550e8400-e29b-41d4-a716-446655440000",
  "message": "Excel file generated successfully"
}
```

### Download Excel

**Endpoint**: `GET /api/v1/download/{file_id}`

**Response**: Excel file download

### Health Check

**Endpoint**: `GET /health`

**Response**:
```json
{
  "status": "healthy",
  "service": "AI Excel Generator",
  "version": "1.0.0"
}
```

## Mock Data Mode

The application supports a mock data mode that allows it to run without external AI APIs. This is useful for testing, demonstrations, and offline operation.

### How It Works

- **No External APIs**: Data is loaded from JSON files in the `backend/mock_data/` directory
- **Dynamic Loading**: Topics are normalized to filenames (e.g., "Python Data Types" → `python_data_types.json`)
- **Custom Datasets**: Evaluators can add new JSON files for any topic
- **Fallback Behavior**: Unknown topics automatically use default structured content

### Configuration

To use mock mode, set in `backend/.env`:

```env
AI_PROVIDER=mock
```

To switch to Gemini API:

```env
AI_PROVIDER=gemini
GEMINI_API_KEY=your_api_key_here
```

### Adding Custom Datasets

1. Create a JSON file in `backend/mock_data/` with the topic name (lowercase, underscores)
2. Follow the JSON schema:

```json
{
  "title": "Topic Title",
  "rows": [
    {
      "concept": "Concept Name",
      "description": "Clear description",
      "example": "Practical example"
    }
  ]
}
```

3. Restart the backend server
4. Enter the topic in the frontend to generate Excel files

**Example**: Create `machine_learning.json` to support "Machine Learning" topic

### Available Datasets

The following datasets are included by default:
- Python Data Types
- Java Data Types
- OAuth 2.0 Components and Flow
- Cloud Computing Service Models
- RAG Models
- REST API Concepts
- Microservices Architecture
- Database Normalization

### Unknown Topics

When a topic has no matching JSON file, the system automatically generates structured placeholder content with generic concepts like "Overview", "Key Components", "Benefits", etc. This ensures ANY topic works without requiring pre-built datasets.

For detailed information, see [docs/MOCK_DATA_GUIDE.md](docs/MOCK_DATA_GUIDE.md)

## Environment Variables

### Backend Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `APP_NAME` | Application name | AI Excel Generator |
| `APP_VERSION` | Application version | 1.0.0 |
| `DEBUG` | Debug mode | True |
| `HOST` | Server host | 0.0.0.0 |
| `PORT` | Server port | 8000 |
| `CORS_ORIGINS` | Allowed CORS origins | ["http://localhost:5173"] |
| `AI_PROVIDER` | AI provider name | mock (default), gemini (optional) |
| `GEMINI_API_KEY` | Gemini API key | (optional, for gemini provider) |
| `AI_MODEL` | AI model name | gemini-2.5-flash |
| `JWT_SECRET_KEY` | JWT secret key | (placeholder) |
| `JWT_ALGORITHM` | JWT algorithm | HS256 |
| `JWT_EXPIRATION_MINUTES` | JWT expiration | 30 |
| `GENERATED_FILES_DIR` | Files directory | ./generated_files |

### Frontend Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `VITE_API_BASE_URL` | Backend API URL | http://localhost:8000 |

## Usage

1. Open the frontend application in your browser
2. Enter a topic (e.g., "Python Data Types")
3. Click "Generate Excel"
4. Wait for the AI to generate content
5. Click "Download Excel File" to download the generated file

## Screenshots

### Topic Input

![Topic Input](docs/screenshots/topic-input.png)

### Generated Excel Success

![Generated Excel Success](docs/screenshots/generated-success.png)

### Sample Excel Output

![Sample Excel Output](docs/screenshots/excel-output.png)

## Development

### Running Tests

**Backend tests**:
```bash
cd backend
pytest tests/ -v
```

**Frontend linting**:
```bash
cd frontend
npm run lint
```

### Code Style

**Backend**:
- Format code with Black: `black app/`
- Sort imports with isort: `isort app/`
- Lint with Flake8: `flake8 app/`

**Frontend**:
- Lint with ESLint: `npm run lint`

## CI/CD Pipeline

The GitHub Actions workflow automatically:

1. **Backend Linting**: Runs Black, isort, Flake8, and mypy
2. **Backend Tests**: Runs pytest with coverage
3. **Frontend Build**: Runs ESLint and builds the frontend
4. **Integration**: Starts the backend server and performs health checks

## Future Enhancements

- [ ] Implement full JWT authentication
- [ ] Add user authentication endpoints
- [ ] Add database for user management
- [ ] Implement file history and management
- [ ] Add more AI provider options (Anthropic, Cohere)
- [ ] Add Excel template customization
- [ ] Implement batch generation
- [ ] Add rate limiting
- [ ] Add file expiration and cleanup
- [ ] Add more Excel formatting options

## Troubleshooting

### Backend Issues

**AI API Errors**: Ensure your `AI_API_KEY` is valid and has sufficient credits.

**Port Already in Use**: Change the `PORT` in `.env` or stop the conflicting process.

**Import Errors**: Ensure all dependencies are installed: `pip install -r requirements.txt`

### Frontend Issues

**CORS Errors**: Ensure the backend `CORS_ORIGINS` includes your frontend URL.

**API Connection Errors**: Verify `VITE_API_BASE_URL` matches the backend URL.

## License

This project is provided as-is for educational and demonstration purposes.

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request
