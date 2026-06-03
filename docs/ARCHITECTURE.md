# Architecture Documentation

## Overview

The AI Excel Generator follows a clean architecture pattern with clear separation of concerns across multiple layers.

## Architecture Layers

### 1. Presentation Layer (Routes)

**Location**: `backend/app/routes/`

**Responsibilities**:
- Define API endpoints
- Handle HTTP request/response
- Route requests to controllers
- Handle HTTP-specific concerns (status codes, headers)

**Example**: `excel_routes.py`

```python
@router.post("/generate-excel")
async def generate_excel(request: GenerateExcelRequest):
    return await excel_controller.generate_excel(request)
```

---

### 2. Controller Layer

**Location**: `backend/app/controllers/`

**Responsibilities**:
- Orchestrate business logic
- Coordinate between services
- Handle application-level errors
- Transform data between layers

**Example**: `excel_controller.py`

```python
class ExcelController:
    async def generate_excel(self, request):
        content = await ai_service.generate_content(request.topic)
        file_id = generate_file_id()
        excel_service.generate_excel(content, file_id)
        return GenerateExcelResponse(file_id=file_id, ...)
```

---

### 3. Service Layer

**Location**: `backend/app/services/`

**Responsibilities**:
- Implement business logic
- Interact with external systems (AI APIs, file system)
- Maintain state where necessary
- Provide reusable functionality

**Services**:

#### AI Service (`ai_service.py`)
- Abstract AI provider interface
- Mock data provider implementation
- Gemini API provider implementation (optional)
- Response parsing and validation
- Error handling for API calls

#### Excel Service (`excel_service.py`)
- Excel file generation using openpyxl
- Cell formatting and styling
- Column width adjustment
- File I/O operations

---

### 4. Schema Layer

**Location**: `backend/app/schemas/`

**Responsibilities**:
- Define data models using Pydantic
- Validate input/output data
- Provide type hints
- Document API contracts

**Example**: `excel.py`

```python
class GenerateExcelRequest(BaseModel):
    topic: str = Field(..., min_length=1, max_length=200)
```

---

### 5. Utility Layer

**Location**: `backend/app/utils/`

**Responsibilities**:
- Provide helper functions
- Handle cross-cutting concerns
- File operations
- Logging configuration

**Utilities**:

#### Logger (`logger.py`)
- Centralized logging setup
- Console and file handlers
- Configurable log levels

#### File Utils (`file_utils.py`)
- File path management
- Directory creation
- File existence checks
- File deletion

---

### 6. Middleware Layer

**Location**: `backend/app/middleware/`

**Responsibilities**:
- Cross-cutting concerns
- Request/response processing
- Authentication (placeholder)
- Logging (handled by FastAPI)

**Example**: `auth_middleware.py`

---

## Data Flow

### Excel Generation Flow

```mermaid
sequenceDiagram
    participant UI as React Frontend
    participant Router as FastAPI Router
    participant Controller as Excel Controller
    participant AI as AI Service
    participant Excel as Excel Service
    participant File as File System
    
    UI->>Router: POST /api/v1/generate-excel
    Router->>Controller: generate_excel(request)
    Controller->>AI: generate_content(topic)
    AI->>AI: Load mock data or call AI API
    AI-->>Controller: AIContentResponse
    Controller->>Controller: Generate file_id
    Controller->>Excel: generate_excel(content, file_id)
    Excel->>File: Save .xlsx file
    Excel-->>Controller: file_path
    Controller-->>Router: GenerateExcelResponse
    Router-->>UI: JSON response
```

### Download Flow

```mermaid
sequenceDiagram
    participant UI as React Frontend
    participant Router as FastAPI Router
    participant File as File System
    
    UI->>Router: GET /api/v1/download/{file_id}
    Router->>File: Check file exists
    File-->>Router: File path
    Router-->>UI: FileResponse (binary)
```

---

## Component Interactions

### AI Service Architecture

```mermaid
classDiagram
    class AIProvider {
        <<interface>>
        +generate_content(topic) AIContentResponse
    }
    
    class MockAIProvider {
        -mock_data_dir: Path
        +generate_content(topic) AIContentResponse
        -normalize_topic(topic) str
        -load_json_file(filename) dict
        -generate_default_content(topic) dict
    }
    
    class GeminiProvider {
        -api_key: str
        -model: str
        +generate_content(topic) AIContentResponse
        -build_prompt(topic) str
    }
    
    class AIService {
        -provider: AIProvider
        +generate_content(topic) AIContentResponse
        +close()
        -initialize_provider()
    }
    
    AIProvider <|.. MockAIProvider
    AIProvider <|.. GeminiProvider
    AIService --> AIProvider
```

### Excel Service Architecture

```mermaid
classDiagram
    class ExcelService {
        -header_font: Font
        -header_fill: PatternFill
        -header_alignment: Alignment
        -cell_alignment: Alignment
        -border: Border
        +generate_excel(content, file_id) Path
        -apply_header_style(cell)
        -apply_cell_style(cell)
        -auto_adjust_column_widths(worksheet)
    }
```

---

## Configuration Management

### Settings (`config.py`)

Uses Pydantic Settings for type-safe configuration:

- Environment variable loading
- Type validation
- Default values
- Environment file support

### Configuration Hierarchy

1. Environment variables (highest priority)
2. `.env` file
3. Default values in code

---

## Error Handling Strategy

### Layered Error Handling

1. **Service Layer**: Raises domain-specific exceptions
2. **Controller Layer**: Catches exceptions, transforms to HTTP responses
3. **Route Layer**: Returns appropriate HTTP status codes
4. **Frontend**: Displays user-friendly error messages

### Error Types

- **Validation Errors**: Pydantic validation failures (400)
- **Service Errors**: AI API failures, file system errors (500)
- **Not Found**: File not found (404)

---

## Security Considerations

### Current State

- CORS configuration
- Input validation via Pydantic
- Placeholder JWT middleware

### Future Enhancements

- Full JWT authentication
- Rate limiting
- API key management
- Input sanitization
- File upload limits
- Secure file storage

---

## Scalability Considerations

### Current Design

- Synchronous AI generation (blocks request)
- Local file storage
- In-memory service instances

### Future Enhancements

- Async task queue (Celery/RQ)
- Distributed file storage (S3)
- Horizontal scaling with load balancer
- Caching layer (Redis)
- Database for file metadata

---

## Testing Strategy

### Unit Tests

- Schema validation tests
- Service logic tests
- Utility function tests

### Integration Tests

- API endpoint tests
- Service integration tests
- File generation tests

### Test Coverage

- Backend: pytest
- Frontend: ESLint (linting only)

---

## Deployment Architecture

### Development

```
Frontend (Vite dev server) :5173
    ↓
Backend (Uvicorn) :8000
    ↓
Mock Data Provider (default) or AI API (optional)
```

### Production (Recommended)

```
Nginx (Reverse Proxy)
    ↓
Frontend (Static files)
    ↓
Backend (Gunicorn/Uvicorn)
    ↓
Mock Data Provider or AI API (optional)
    ↓
File Storage (Local/S3)
```

---

## Technology Rationale

### FastAPI
- High performance
- Automatic API documentation
- Type hints support
- Async support
- Pydantic integration

### React + Vite
- Fast development server
- Modern build tooling
- Component-based architecture
- Large ecosystem

### Mock Data Provider
- No API costs
- Reliable and fast
- Easy to extend with new datasets
- Works offline
- Perfect for testing and demonstrations

### openpyxl
- Mature Excel library
- Good formatting support
- Active maintenance
- Pythonic API
