# Quick Start Guide - GitHub Ticket Automation System

## 🚀 Quick Setup (5 minutes)

### Prerequisites
- Python 3.8+
- Node.js 16+
- Git

### Step 1: Clone / Navigate to Project
```bash
cd TicketCreation
```

### Step 2: Run Setup Script
```bash
# Linux / macOS
chmod +x setup.sh
./setup.sh

# Windows (use CMD or PowerShell)
# Run commands from setup.sh manually
```

### Step 3: Configure GitHub
Edit `backend/.env`:
```env
GITHUB_TOKEN=your_token_here
GITHUB_PROJECT_ID=your_project_id
# ... other fields
```

**Get GitHub Token:**
1. GitHub Settings → Developer settings → Personal access tokens
2. Generate new token with `repo` and `project` scopes
3. Copy and paste into .env

### Step 4: Get Project IDs

**Find Project ID:**
1. Go to your GitHub Project V2
2. URL: `github.com/orgs/YOUR_ORG/projects/123` → ID is 123

**Find Field IDs using GraphQL Explorer:**
1. Go to: https://api.github.com/graphql
2. Authenticate with your token
3. Run query (replace with your project ID):
```graphql
{
  node(id: "PVT_YOUR_PROJECT_ID") {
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
            }
          }
        }
      }
    }
  }
}
```

### Step 5: Start Services

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate    # On Windows: venv\Scripts\activate
python -m app.main
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### Step 6: Access Application
- Frontend: http://localhost:3000
- API Docs: http://localhost:8000/docs

## 📝 Usage

1. **Prepare Excel File**
   - Download template from dashboard
   - Fill with ticket details
   - Save as .xlsx

2. **Upload & Preview**
   - Drag file to upload zone
   - Review parsed tickets
   - Adjust if needed

3. **Create Tickets**
   - Optional: Enable dry-run mode
   - Click "Create Tickets"
   - Monitor progress in logs

4. **Review Results**
   - Check created issues on GitHub
   - Download results JSON
   - Export logs for records

## 🔧 Troubleshooting

### Issue: "ModuleNotFoundError"
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

### Issue: "Port 8000 already in use"
```bash
# Change port in backend/.env
PORT=8001
```

### Issue: "CORS Error"
- Check backend is running
- Check `CORS_ORIGINS` in backend/.env
- Verify frontend URL matches

### Issue: "Invalid token"
- Regenerate GitHub token
- Ensure token has correct scopes
- Update backend/.env

### Issue: "Cannot connect to API"
- Check backend is running on port 8000
- Check frontend .env has correct API_URL
- Check firewall/network settings

## 📊 Excel Format Reference

| Title | Description | Assignee | Labels | Sprint | Priority | Status | Story Points |
|-------|-------------|----------|--------|--------|----------|--------|--------------|
| Required | Required | Optional | Optional | Optional | Optional | Optional | Optional |

**Example:**
| Login Bug | Fix redirect on login redirect | john.doe | bug,critical | Sprint 1 | High | Todo | 5 |

## 💡 Tips

1. **Dry-Run First**: Test with dry-run before bulk creation
2. **Small Batches**: Start with 5-10 tickets to test
3. **Template**: Download and use template for consistency
4. **Logs**: Check logs for errors and details
5. **Results**: Export results for records

## 📚 Helpful Links

- [GitHub API Docs](https://docs.github.com/en/rest)
- [GitHub GraphQL](https://docs.github.com/en/graphql)
- [GitHub Projects V2](https://docs.github.com/en/issues/planning-and-tracking-with-projects)
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [React Docs](https://react.dev/)

## 🚀 Docker Setup (Alternative)

Use Docker Compose for easy setup:

```bash
# Build and start containers
docker-compose up -d

# Check logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Stop
docker-compose down
```

**Don't forget to set environment variables in `.env` file before running!**

## 🆘 Still Having Issues?

1. Check detailed README files:
   - `backend/README.md` - Backend documentation
   - `frontend/README.md` - Frontend documentation

2. Check logs:
   - `backend/logs/` - Application logs
   - Browser DevTools - Frontend errors

3. Review the project structure and file organization

---

**Ready to use! 🎉**

Visit http://localhost:3000 and start automating GitHub tickets!
