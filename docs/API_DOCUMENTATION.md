# API Documentation

## Base URL

```
http://localhost:8000
```

## Authentication

Currently, authentication is a placeholder. JWT authentication middleware is structured but not implemented.

**TODO**: Implement JWT authentication for protected endpoints.

## Endpoints

### 1. Generate Excel File

Generate an Excel file based on a provided topic using AI.

**Endpoint**: `POST /api/v1/generate-excel`

**Request Headers**:
```
Content-Type: application/json
```

**Request Body**:
```json
{
  "topic": "Python Data Types"
}
```

**Request Parameters**:

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| topic | string | Yes | Topic to generate Excel for (1-200 characters) |

**Success Response**:
- **Code**: 200 OK
- **Content-Type**: application/json

```json
{
  "file_id": "550e8400-e29b-41d4-a716-446655440000",
  "download_url": "/api/v1/download/550e8400-e29b-41d4-a716-446655440000",
  "message": "Excel file generated successfully"
}
```

**Error Responses**:

**400 Bad Request**:
```json
{
  "detail": [
    {
      "loc": ["body", "topic"],
      "msg": "ensure this value has at least 1 characters",
      "type": "value_error.any_str.min_length"
    }
  ]
}
```

**500 Internal Server Error**:
```json
{
  "detail": "Failed to generate Excel file: AI service returned invalid response"
}
```

**Example cURL**:
```bash
curl -X POST http://localhost:8000/api/v1/generate-excel \
  -H "Content-Type: application/json" \
  -d '{"topic": "Python Data Types"}'
```

---

### 2. Download Excel File

Download a generated Excel file by its ID.

**Endpoint**: `GET /api/v1/download/{file_id}`

**Path Parameters**:

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| file_id | string | Yes | Unique identifier for the file |

**Success Response**:
- **Code**: 200 OK
- **Content-Type**: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
- **Content-Disposition**: attachment; filename="generated_excel_{file_id}.xlsx"

The response body contains the Excel file binary data.

**Error Responses**:

**404 Not Found**:
```json
{
  "detail": "File not found"
}
```

**Example cURL**:
```bash
curl -X GET http://localhost:8000/api/v1/download/550e8400-e29b-41d4-a716-446655440000 \
  --output excel_file.xlsx
```

---

### 3. Health Check

Check the health status of the service.

**Endpoint**: `GET /health`

**Success Response**:
- **Code**: 200 OK
- **Content-Type**: application/json

```json
{
  "status": "healthy",
  "service": "AI Excel Generator",
  "version": "1.0.0"
}
```

**Example cURL**:
```bash
curl -X GET http://localhost:8000/health
```

---

### 4. Root Endpoint

Get basic information about the service.

**Endpoint**: `GET /`

**Success Response**:
- **Code**: 200 OK
- **Content-Type**: application/json

```json
{
  "message": "Welcome to AI Excel Generator",
  "version": "1.0.0",
  "status": "running"
}
```

---

## Data Models

### GenerateExcelRequest

```typescript
{
  topic: string;  // 1-200 characters
}
```

### GenerateExcelResponse

```typescript
{
  file_id: string;
  download_url: string;
  message: string;
}
```

### AIContentResponse (Internal)

```typescript
{
  title: string;
  rows: Array<{
    concept: string;
    description: string;
    example: string;
  }>;
}
```

### ErrorResponse

```typescript
{
  error: string;
  detail?: string;
}
```

---

## Error Codes

| Status Code | Description |
|-------------|-------------|
| 200 | Success |
| 400 | Bad Request - Invalid input |
| 404 | Not Found - File not found |
| 500 | Internal Server Error - Server error |

---

## Rate Limiting

Currently, no rate limiting is implemented.

**TODO**: Add rate limiting to prevent abuse.

---

## CORS

The API supports CORS for the following origins (configurable):

- http://localhost:5173
- http://localhost:3000

Allowed methods: All
Allowed headers: All

---

## Logging

The API logs the following events:

- Request received
- AI generation started
- AI generation completed
- Excel generation completed
- Download requested
- Errors

Logs are written to:
- Console (stdout)
- File: `backend/logs/app.log`

---

## Interactive API Documentation

FastAPI provides interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

These interfaces allow you to:
- View all endpoints
- Test API calls directly
- View request/response schemas
- Download OpenAPI specification
