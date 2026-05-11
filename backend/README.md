# Backend - GitHub Ticket Automation System

FastAPI-based REST API for automated GitHub ticket creation from Excel files.

## 📋 Overview

This backend service:
- Handles Excel file uploads and parsing
- Creates GitHub issues via REST API
- Integrates with GitHub Projects V2 using GraphQL
- Manages concurrent ticket creation
- Provides comprehensive logging and error handling

## 🏗️ Architecture

### Directory Structure

```
backend/
├── app/
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py          # Configuration management
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── ticket_model.py      # Pydantic models
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── github_service.py    # GitHub REST API
│   │   ├── excel_service.py     # Excel parsing
│   │   └── project_service.py   # GitHub Projects V2 GraphQL
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   └── tickets.py           # API endpoints
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── logger.py            # Logging setup
│   │   └── helpers.py           # Utility functions
│   │
│   ├── middleware/
│   │   └── __init__.py          # Custom middleware
│   │
│   ├── __init__.py
│   └── main.py                  # FastAPI app initialization
│
├── uploads/                     # Uploaded Excel files
├── logs/                        # Application logs
├── requirements.txt             # Python dependencies
├── .env                         # Environment variables
├── .env.example                 # Example .env file
└── .gitignore
```

## 🚀 Installation & Setup

### 1. Prerequisites
```bash
python --version  # 3.8+
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate
# On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
cp .env.example .env
# Edit .env with your GitHub credentials
```

### 5. Run Server
```bash
# Development mode
python -m app.main

# With Uvicorn directly
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Server will be available at `http://localhost:8000`

## 📚 API Reference

### Endpoints

#### 1. Upload Excel File
- **URL**: `POST /api/upload`
- **Content-Type**: `multipart/form-data`
- **Parameters**:
  - `file`: Excel file (.xlsx or .xls)

**Success Response (200):**
```json
{
  "success": true,
  "data": {
    "tickets": [
      {
        "title": "Login Bug",
        "description": "Fix login redirect",
        "assignee": "diya",
        "labels": "bug,backend",
        "sprint": "Sprint 12",
        "priority": "High",
        "status": "Todo",
        "story_points": 3
      }
    ],
    "total": 1,
    "errors": [],
    "file_path": "uploads/filename.xlsx"
  },
  "message": "Successfully parsed 1 tickets"
}
```

#### 2. Create Tickets
- **URL**: `POST /api/create-tickets`
- **Content-Type**: `application/json`

**Request Body:**
```json
{
  "tickets": [
    {
      "title": "Login Bug",
      "description": "Fix login redirect",
      "assignee": "diya",
      "labels": "bug,backend",
      "sprint": "Sprint 12",
      "priority": "High",
      "status": "Todo",
      "story_points": 3
    }
  ],
  "dry_run": false
}
```

**Success Response (200):**
```json
{
  "success": true,
  "data": {
    "total": 1,
    "successful": 1,
    "failed": 0,
    "results": [
      {
        "ticket": {...},
        "success": true,
        "issue_number": 123,
        "issue_url": "''''''''",
        "created_at": "2024-05-11T12:34:56"
      }
    ],
    "processing_time_seconds": 2.5
  },
  "message": "Ticket creation completed"
}
```

#### 3. Get Project Fields
- **URL**: `GET /api/project-fields`

**Response (200):**
```json
{
  "success": true,
  "data": {
    "fields": [
      {
        "id": "PVTF_...",
        "name": "Priority",
        "type": "SINGLE_SELECT",
        "options": [
          {"id": "...", "name": "High"},
          {"id": "...", "name": "Medium"},
          {"id": "...", "name": "Low"}
        ]
      }
    ]
  }
}
```

#### 4. Health Check
- **URL**: `GET /api/health`

**Response (200):**
```json
{
  "success": true,
  "data": {
    "status": "healthy"
  },
  "message": "Server is running"
}
```

## 🔧 Service Documentation

### ExcelService

**Methods:**
- `validate_excel_file(file_path: str) -> bool` - Validate Excel file format
- `get_sheet_names(file_path: str) -> List[str]` - Get all sheet names
- `parse_excel_file(file_path: str) -> tuple` - Parse and extract tickets
- `validate_tickets(tickets: List) -> tuple` - Validate ticket list

**Example:**
```python
from app.services.excel_service import ExcelService

excel_service = ExcelService()
tickets, errors = excel_service.parse_excel_file("file.xlsx")
```

### GitHubService

**Methods:**
- `create_issue(title, body, assignees, labels) -> Dict` - Create GitHub issue
- `create_issue_async(...)` - Create issue asynchronously
- `get_issue(issue_number) -> Dict` - Get issue details
- `update_issue(issue_number, ...) -> Dict` - Update issue
- `add_issue_comment(issue_number, body) -> Dict` - Add comment
- `validate_assignees(assignees) -> Dict` - Validate GitHub usernames

**Example:**
```python
from app.services.github_service import GitHubService

github_service = GitHubService()
issue = github_service.create_issue(
    title="Bug Fix",
    body="Description",
    assignees=["username"],
    labels=["bug"]
)
```

### ProjectService

**Methods:**
- `execute_graphql(query, variables) -> Dict` - Execute GraphQL query
- `add_issue_to_project(issue_id) -> bool` - Add issue to project
- `update_project_field(item_id, field_id, value) -> bool` - Update field
- `get_project_fields() -> List[Dict]` - Get project fields
- `get_field_options(field_id) -> List[Dict]` - Get field options
- `find_option_id(field_id, option_name) -> str` - Find option ID by name

**Example:**
```python
from app.services.project_service import ProjectService

project_service = ProjectService()
fields = project_service.get_project_fields()
```

## 📊 Data Models

### TicketRow
```python
{
    "title": str,              # Required
    "description": str,        # Optional
    "assignee": str,           # Optional
    "labels": str,             # Optional (comma-separated)
    "sprint": str,             # Optional
    "priority": str,           # Optional
    "status": str,             # Optional
    "story_points": int        # Optional (>=0)
}
```

### CreateTicketsRequest
```python
{
    "tickets": List[TicketRow],
    "dry_run": bool
}
```

### CreateTicketsResponse
```python
{
    "total": int,
    "successful": int,
    "failed": int,
    "results": List[TicketCreationResult],
    "processing_time_seconds": float
}
```

## 🔐 Configuration

### Environment Variables

```env
# GitHub
GITHUB_TOKEN=your_token
GITHUB_OWNER=47B-Obsidian
GITHUB_REPO=Management
GITHUB_PROJECT_ID=PVT_...

# Field IDs
GITHUB_SPRINT_FIELD_ID=PVTF_...
GITHUB_STATUS_FIELD_ID=PVTF_...
GITHUB_PRIORITY_FIELD_ID=PVTF_...
GITHUB_STORY_POINTS_FIELD_ID=PVTF_...

# Application
DEBUG=False
HOST=0.0.0.0
PORT=8000

# File Upload
MAX_UPLOAD_SIZE=10485760
UPLOAD_DIRECTORY=uploads

# Concurrency
MAX_CONCURRENT_REQUESTS=10
REQUEST_TIMEOUT=30

# CORS
CORS_ORIGINS=["http://localhost:3000"]
```

## 🔄 Asynchronous Processing

The backend supports concurrent ticket creation:

- **Semaphore limiting**: Prevents overwhelming GitHub API (default: 10 concurrent)
- **Async/await**: Non-blocking I/O operations
- **Error isolation**: One ticket failure doesn't affect others
- **Progressive responses**: Results available as tickets are created

```python
# Ticket creation uses asyncio.gather with semaphore
results = await asyncio.gather(
    *[create_single_ticket(ticket) for ticket in tickets],
    return_exceptions=False
)
```

## 📝 Logging

Logs are stored in `logs/` directory with:
- **Console output**: INFO level
- **File output**: DEBUG level
- **Daily rotation**: Separate logs per day
- **Modules**: Separate loggers for app, github, excel, project

**Access logs:**
```bash
tail -f logs/app_*.log
```

## 🐛 Error Handling

### Standard Error Response
```json
{
  "success": false,
  "status_code": 400,
  "error_code": "ERROR_CODE",
  "message": "Error description",
  "details": {...},
  "timestamp": "2024-05-11T12:34:56"
}
```

### Common Error Codes
- `INVALID_FILE_TYPE` - Wrong file format
- `INVALID_EXCEL` - Excel validation failed
- `PARSE_ERROR` - Failed to parse Excel
- `UPLOAD_ERROR` - File upload failed
- `CREATION_ERROR` - Ticket creation failed
- `FETCH_ERROR` - Failed to fetch data

## 🧪 Testing

### Manual Testing

**Test file upload:**
```bash
curl -X POST http://localhost:8000/api/upload \
  -F "file=@test.xlsx"
```

**Test ticket creation:**
```bash
curl -X POST http://localhost:8000/api/create-tickets \
  -H "Content-Type: application/json" \
  -d '{"tickets": [...], "dry_run": true}'
```

**Health check:**
```bash
curl http://localhost:8000/api/health
```

### Using Python
```python
import requests

# Upload
files = {'file': open('test.xlsx', 'rb')}
response = requests.post('http://localhost:8000/api/upload', files=files)

# Create tickets
data = {
    'tickets': [...],
    'dry_run': True
}
response = requests.post('http://localhost:8000/api/create-tickets', json=data)
```

## 📈 Performance Optimization

1. **Connection pooling**: Reuse HTTP connections
2. **Concurrent requests**: Use asyncio for parallel operations
3. **Batch processing**: Process tickets in groups
4. **Caching**: Cache project fields
5. **Rate limiting**: Respect GitHub API rate limits

## 🚀 Production Deployment

### Using Gunicorn
```bash
pip install gunicorn
gunicorn app.main:app -w 4 -b 0.0.0.0:8000
```

### Using Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app ./app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Environment Setup
- Set `DEBUG=False`
- Configure production CORS origins
- Use persistent storage for logs
- Enable HTTPS/SSL
- Set up monitoring and alerting

## 📚 Dependencies

See `requirements.txt` for complete list:
- FastAPI 0.104.1
- Uvicorn 0.24.0
- Pydantic 2.5.3
- pandas 2.1.4
- requests 2.31.0
- aiohttp 3.9.2

## 🆘 Troubleshooting

**"ModuleNotFoundError"**
```bash
pip install -r requirements.txt
```

**"Port 8000 already in use"**
```bash
uvicorn app.main:app --port 8001
```

**"Invalid token"**
- Check `.env` for correct token
- Verify token scopes: `repo`, `project`

**"GraphQL errors"**
- Verify Project ID format
- Check field IDs match your project
- Use GraphQL Explorer to debug

---

**API Documentation**: http://localhost:8000/docs
