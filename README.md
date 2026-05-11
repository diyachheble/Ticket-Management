# GitHub Ticket Automation System

A complete end-to-end automation system for creating GitHub issues from Excel files. This project allows users to bulk upload tickets and automatically create GitHub issues with proper assignments, labels, and project management integration.

## 🎯 Features

- ✅ **Excel File Upload** - Drag & drop or click to upload Excel files
- ✅ **Automatic Issue Creation** - Create multiple GitHub issues in batch
- ✅ **Assignment Management** - Automatically assign issues to team members
- ✅ **Label Management** - Add multiple labels to issues
- ✅ **Project Integration** - Add issues to GitHub Projects V2
- ✅ **Sprint Management** - Assign issues to sprints
- ✅ **Progress Tracking** - Real-time creation progress and logs
- ✅ **Dry Run Mode** - Test without creating actual issues
- ✅ **Error Handling** - Comprehensive error logging and retry capability
- ✅ **Modern UI** - Clean, responsive dashboard with Tailwind CSS

## 🛠 Tech Stack

### Backend
- **Framework**: FastAPI
- **Server**: Uvicorn
- **Language**: Python 3.8+
- **Database**: None (stateless API)
- **Key Libraries**:
  - pandas & openpyxl (Excel parsing)
  - requests & aiohttp (API calls)
  - python-dotenv (Configuration)

### Frontend
- **Framework**: React 18
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **HTTP Client**: Axios
- **Key Libraries**:
  - react-dropzone (File upload)
  - react-hot-toast (Notifications)

## 📋 Project Structure

```
TicketCreation/
├── backend/
│   ├── app/
│   │   ├── config/          # Configuration files
│   │   ├── models/          # Pydantic models
│   │   ├── routes/          # API endpoints
│   │   ├── services/        # Business logic
│   │   ├── utils/           # Helper functions
│   │   ├── middleware/      # Custom middleware
│   │   └── main.py          # FastAPI app
│   ├── uploads/             # Uploaded files
│   ├── logs/                # Application logs
│   ├── requirements.txt     # Python dependencies
│   ├── .env                 # Environment variables
│   └── .gitignore
│
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── pages/           # Page components
│   │   ├── services/        # API client services
│   │   ├── hooks/           # Custom React hooks
│   │   ├── utils/           # Utility functions
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── .env
│   └── .gitignore
│
└── README.md
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn
- GitHub Personal Access Token
- GitHub Project V2 ID

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` with your GitHub credentials and project details.

5. **Run backend server**
   ```bash
   python -m app.main
   # or
   uvicorn app.main:app --reload
   ```
   Server will start at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Configure environment variables** (optional)
   ```bash
   cp .env.example .env
   ```

4. **Run development server**
   ```bash
   npm run dev
   ```
   Application will open at `http://localhost:3000`

5. **Build for production**
   ```bash
   npm run build
   ```

## ⚙️ Configuration

### Environment Variables (.env)

#### GitHub Configuration
```env
GITHUB_TOKEN=your_personal_access_token
GITHUB_OWNER=
GITHUB_REPO=
GITHUB_PROJECT_ID=PVT_kwDOBLxx...
GITHUB_SPRINT_FIELD_ID=PVTF_lw...
GITHUB_STATUS_FIELD_ID=PVTF_lw...
GITHUB_PRIORITY_FIELD_ID=PVTF_lw...
GITHUB_STORY_POINTS_FIELD_ID=PVTF_lw...
```

#### Application Configuration
```env
DEBUG=False
HOST=0.0.0.0
PORT=8000
MAX_UPLOAD_SIZE=10485760  # 10MB
MAX_CONCURRENT_REQUESTS=10
CORS_ORIGINS=["http://localhost:3000"]
```

### Finding GitHub Project IDs

1. **Project ID**: Go to your GitHub Project V2 → Settings → Copy from URL or use GraphQL Explorer
2. **Field IDs**: Use the GraphQL Explorer to query your project:
   ```graphql
   query {
     node(id: "YOUR_PROJECT_ID") {
       ... on ProjectV2 {
         fields(first: 20) {
           edges {
             node {
               ... on ProjectV2Field {
                 id
                 name
               }
               ... on ProjectV2SingleSelectField {
                 id
                 name
                 options {
                   id
                   name
                 }
               }
             }
           }
         }
       }
     }
   }
   ```

## 📊 Excel File Format

Your Excel file should have the following columns:

| Title | Description | Assignee | Labels | Sprint | Priority | Status | Story Points |
|-------|-------------|----------|--------|--------|----------|--------|--------------|
| Login Bug | Fix login redirect | username | bug,backend | Sprint 12 | High | Todo | 3 |
| Dashboard | Create dashboard | user2 | feature,frontend | Sprint 13 | Medium | In Progress | 5 |

### Column Details
- **Title** (Required): Issue title (max 255 chars)
- **Description** (Required): Issue body/description
- **Assignee** (Optional): GitHub username
- **Labels** (Optional): Comma-separated label names
- **Sprint** (Optional): Sprint name from project
- **Priority** (Optional): Priority level (High, Medium, Low)
- **Status** (Optional): Status from project (Todo, In Progress, Done)
- **Story Points** (Optional): Integer value (0+)

## 🔌 API Endpoints

### 1. Upload File
```http
POST /api/upload
Content-Type: multipart/form-data

file: <multipart-file>
```

**Response:**
```json
{
  "success": true,
  "data": {
    "tickets": [...],
    "total": 10,
    "errors": [],
    "file_path": "uploads/filename.xlsx"
  }
}
```

### 2. Create Tickets
```http
POST /api/create-tickets
Content-Type: application/json

{
  "tickets": [...],
  "dry_run": false
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "total": 10,
    "successful": 9,
    "failed": 1,
    "results": [...],
    "processing_time_seconds": 5.2
  }
}
```

### 3. Get Project Fields
```http
GET /api/project-fields
```

**Response:**
```json
{
  "success": true,
  "data": {
    "fields": [...]
  }
}
```

### 4. Health Check
```http
GET /api/health
```

## 🔐 Security Considerations

1. **Token Security**: Keep GitHub token in `.env` file (never commit to version control)
2. **File Upload**: Validate and sanitize uploaded files
3. **CORS**: Configure allowed origins in `.env`
4. **API Rate Limiting**: Implement request throttling for bulk operations
5. **Access Control**: Use GitHub token scopes appropriately

## 📝 Usage Workflow

1. **Prepare Excel File**
   - Create Excel file with ticket details
   - Download template from dashboard if needed
   - Ensure all required columns are present

2. **Upload File**
   - Drag & drop file or click to select
   - System parses and validates file
   - Preview tickets before creation

3. **Review & Configure**
   - Check parsed ticket data
   - Optionally enable dry-run mode
   - Verify assignees and labels

4. **Create Tickets**
   - Click "Create Tickets" button
   - Monitor progress in real-time
   - View success/failure results

5. **Download Results**
   - View creation details
   - Download results as JSON
   - Download logs for records

## 🐛 Troubleshooting

### Common Issues

**1. "Invalid GitHub Token"**
- Verify token in `.env` file
- Ensure token has `repo`, `project` scopes
- Check token hasn't expired

**2. "Project not found"**
- Verify `GITHUB_PROJECT_ID` is correct
- Ensure you have access to the project
- Check project is V2 (not classic)

**3. "Assignee not found"**
- Use GitHub usernames, not display names
- Verify user is member of organization
- Check username spelling

**4. "CORS errors"**
- Check frontend URL in `CORS_ORIGINS`
- Verify backend is accessible from frontend URL
- Check browser console for specific errors

**5. "File too large"**
- Check file size (max 10MB by default)
- Reduce number of rows in Excel
- Split into multiple files

## 🚀 Performance Tips

1. **Batch Size**: Limit concurrent requests (default: 10)
2. **File Size**: Keep Excel files under 5MB for best performance
3. **Network**: Use wired connection for large batch uploads
4. **Schedule**: Run during off-peak hours for bulk operations
5. **Monitoring**: Check logs for bottlenecks

## 📚 API Documentation

Interactive API documentation available at:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🧪 Testing

### Manual Testing
1. Download template Excel file
2. Add test tickets
3. Upload and test with dry-run mode
4. Verify results before bulk creation

### Dry-Run Mode
Enable dry-run to test without creating actual issues:
- Issues are not created in GitHub
- Response simulates successful creation
- Useful for validation before bulk operations

## 📦 Deployment

### Backend Deployment (Production)

**Using Gunicorn:**
```bash
pip install gunicorn
gunicorn app.main:app -w 4 -b 0.0.0.0:8000
```

**Using Docker:**
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app ./app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Frontend Deployment (Production)

**Build:**
```bash
npm run build
```

**Deploy dist folder to:**
- Vercel
- Netlify
- AWS S3 + CloudFront
- GitHub Pages

## 📝 License

MIT License - feel free to use for personal and commercial projects.

## 👥 Contributing

Contributions welcome! Please follow these guidelines:
1. Fork the repository
2. Create feature branch
3. Make changes and test
4. Submit pull request

## 📞 Support

For issues and questions:
- Check troubleshooting section
- Review API documentation
- Check application logs at `backend/logs/`

## 🎓 Learning Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [GitHub API Documentation](https://docs.github.com/en/rest)
- [GitHub GraphQL API](https://docs.github.com/en/graphql)
- [Tailwind CSS Documentation](https://tailwindcss.com/)

---

