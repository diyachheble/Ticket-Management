# 🎉 GitHub Ticket Automation System - Setup Complete!

**Date**: May 11, 2026

## ✅ Setup Status

| Component | Status | URL | Port |
|-----------|--------|-----|------|
| Backend (FastAPI) | ✅ Running | http://localhost:8000 | 8000 |
| Frontend (React) | ✅ Running | http://localhost:3000 | 3000 |
| API Docs | ✅ Available | http://localhost:8000/docs | 8000 |

## 🚀 What's Running

### Backend (FastAPI)
```
Terminal: Running on http://localhost:8000
- API Endpoints: /api/upload, /api/create-tickets, /api/project-fields, /api/health
- Swagger Docs: http://localhost:8000/docs
- Command: /home/diya-chheble/Experiment/TicketCreation/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Frontend (React + Vite)
```
Terminal: Running on http://localhost:3000
- Dashboard UI: http://localhost:3000
- Command: npm run dev (from /home/diya-chheble/Experiment/TicketCreation/frontend)
```

## 🔧 Configuration Required

### 1. Backend Configuration (.env)

**File**: `/home/diya-chheble/Experiment/TicketCreation/backend/.env`

```env
# GitHub Authentication
GITHUB_TOKEN=YOUR_TOKEN_HERE
GITHUB_OWNER=47B-Obsidian
GITHUB_REPO=Management
GITHUB_PROJECT_ID=YOUR_PROJECT_ID

# GitHub Project Fields
GITHUB_SPRINT_FIELD_ID=YOUR_SPRINT_FIELD_ID
GITHUB_STATUS_FIELD_ID=YOUR_STATUS_FIELD_ID
GITHUB_PRIORITY_FIELD_ID=YOUR_PRIORITY_FIELD_ID
GITHUB_STORY_POINTS_FIELD_ID=YOUR_STORY_POINTS_FIELD_ID
```

### 2. How to Get Your Credentials

#### GitHub Personal Access Token
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Select scopes:
   - `repo` (full repository access)
   - `project` (project management)
   - `read:org` (organization access)
4. Copy the token and paste into `.env`

#### Project ID
1. Open: https://github.com/orgs/47B-Obsidian/projects
2. Click your "7Seers-Planning" project
3. Look at the URL: `github.com/orgs/47B-Obsidian/projects/123`
4. Your Project ID is `123` (or the full ProjectV2 ID)

#### Field IDs (Sprint, Status, Priority, Story Points)
Using GraphQL Explorer:

1. Visit: https://api.github.com/graphql
2. Authenticate with your GitHub token
3. Run this query (replace `YOUR_PROJECT_ID` with your actual ID):

```graphql
{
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

4. Copy the IDs for each field:
   - Sprint → `GITHUB_SPRINT_FIELD_ID`
   - Status → `GITHUB_STATUS_FIELD_ID`
   - Priority → `GITHUB_PRIORITY_FIELD_ID`
   - Story Points → `GITHUB_STORY_POINTS_FIELD_ID`

### 3. Update .env File

```bash
nano /home/diya-chheble/Experiment/TicketCreation/backend/.env
```

Paste your credentials and save (Ctrl+X, Y, Enter in nano).

## 📖 How to Use

### Step 1: Prepare Excel File
- Download template from the dashboard
- Fill with ticket information
- Save as `.xlsx` or `.xls`

### Step 2: Upload to Dashboard
1. Open: http://localhost:3000
2. Click upload area or drag file
3. Review parsed tickets
4. Click "Proceed to Create"

### Step 3: Create Tickets
- **Test First**: Enable "Dry Run Mode" to test without creating
- **Review**: Check the test results in logs
- **Create**: Disable dry-run and create real tickets

### Step 4: Monitor Results
- View real-time progress
- Check creation logs
- Download results as JSON

## 📊 Excel Format Reference

Your Excel file should have these columns:

| Title | Description | Assignee | Labels | Sprint | Priority | Status | Story Points |
|-------|-------------|----------|--------|--------|----------|--------|--------------|
| Required | Required | Optional | Optional | Optional | Optional | Optional | Optional |

**Example:**
| Login Bug | Fix login redirect issue | john.doe | bug,backend | Sprint 1 | High | Todo | 3 |

## 🧪 Test the API

### Test Health Check
```bash
curl http://localhost:8000/api/health
```

### Expected Response
```json
{
  "success": true,
  "status_code": 200,
  "message": "Server is running",
  "data": {
    "status": "healthy"
  }
}
```

### Browse API Documentation
Visit: **http://localhost:8000/docs**

This shows all available endpoints with:
- Detailed descriptions
- Request/response examples
- Try-it-out feature

## 📁 Project Locations

```
Backend:  /home/diya-chheble/Experiment/TicketCreation/backend
Frontend: /home/diya-chheble/Experiment/TicketCreation/frontend
```

### Key Files
```
Backend Config:     backend/.env
Backend Logs:       backend/logs/app_*.log
Frontend Config:    frontend/.env
Uploads:            backend/uploads/
```

## 🛠️ Useful Commands

### Backend (Terminal 1)
```bash
# Navigate to backend
cd /home/diya-chheble/Experiment/TicketCreation/backend

# View logs
tail -f logs/app_*.log

# Check status
curl http://localhost:8000/api/health
```

### Frontend (Terminal 2)
```bash
# Navigate to frontend
cd /home/diya-chheble/Experiment/TicketCreation/frontend

# Check if running
curl http://localhost:3000 | head -1
```

### Stop Services
```bash
# Backend terminal: Ctrl+C
# Frontend terminal: Ctrl+C
```

### Restart Services
```bash
# Backend: Rerun from backend/
/home/diya-chheble/Experiment/TicketCreation/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# Frontend: Rerun from frontend/
npm run dev
```

## 🐛 Troubleshooting

### "Cannot connect to backend"
- Check backend is running: `curl http://localhost:8000/api/health`
- Make sure port 8000 is not blocked
- Check CORS in backend/.env

### "File upload fails"
- Check file is .xlsx or .xls format
- File size under 10MB
- Check backend logs: `tail -f backend/logs/app_*.log`

### "Invalid token error"
- Verify token has correct scopes
- Regenerate token if expired
- Check .env file has token without extra spaces

### "Project field not found"
- Verify Field IDs are correct
- Use GraphQL Explorer to confirm IDs
- Check field exists in your project

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| [README.md](../README.md) | Main project documentation |
| [QUICKSTART.md](../QUICKSTART.md) | 5-minute setup guide |
| [backend/README.md](../backend/README.md) | Backend API reference |
| [frontend/README.md](../frontend/README.md) | Frontend components |
| [FILES.md](../FILES.md) | File structure |

## 🎯 Next Steps

1. **Configure GitHub Credentials** (required)
   ```bash
   nano /home/diya-chheble/Experiment/TicketCreation/backend/.env
   ```

2. **Test with Dry-Run Mode** (recommended)
   - Upload test Excel file
   - Enable "Dry Run Mode"
   - Check results without creating real issues

3. **Create Your First Tickets**
   - Once confident with dry-run
   - Disable dry-run mode
   - Create real GitHub issues

4. **Monitor and Export**
   - Check GitHub repo for created issues
   - Download logs and results
   - Review project fields

## ✨ Features Ready to Use

✅ Drag-and-drop file upload
✅ Real-time ticket preview
✅ Concurrent ticket creation
✅ Dry-run testing mode
✅ Comprehensive logging
✅ Result export (JSON)
✅ Progress tracking
✅ Error handling
✅ API documentation
✅ Responsive UI

## 📞 Support

- **API Docs**: http://localhost:8000/docs
- **Backend Logs**: `backend/logs/app_YYYYMMDD.log`
- **Frontend Console**: Open DevTools (F12) in browser
- **Error Messages**: Check both API logs and frontend console

---

## 🎉 Ready to Go!

Your GitHub Ticket Automation System is now:
- ✅ Installed
- ✅ Configured (partially - add GitHub credentials)
- ✅ Running
- ✅ Ready to use

**Next: Add your GitHub credentials to `.env` and start automating!**

For detailed instructions, see: [QUICKSTART.md](../QUICKSTART.md)

---

**Generated**: May 11, 2026
**System**: Ubuntu/Linux
**Python**: 3.12
**Node**: npm
**Status**: Fully Operational ✅
