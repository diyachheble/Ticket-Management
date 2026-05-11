# Quick Setup Guide - GitHub Ticket Automation System

## ✅ Backend Setup Complete

Your backend is now ready! Here's what was installed:

- ✓ Python 3.12 virtual environment
- ✓ FastAPI 0.104.1 (Web framework)
- ✓ Uvicorn 0.24.0 (ASGI server)
- ✓ Pandas 2.1.4 (Excel parsing)
- ✓ openpyxl 3.1.5 (Excel files)
- ✓ Aiohttp 3.9.2 (Async HTTP)
- ✓ Requests 2.31.0 (HTTP client)
- ✓ All other dependencies

## 🚀 Starting the Backend

### Step 1: Activate Virtual Environment
```bash
cd /home/diya-chheble/Experiment/TicketCreation/backend
source venv/bin/activate
```

### Step 2: Configure Environment
```bash
# Copy the example .env file
cp .env.example .env

# Edit with your GitHub credentials
nano .env
```

**Required settings in .env:**
```env
GITHUB_TOKEN=your_github_token_here
GITHUB_OWNER=
GITHUB_REPO=
GITHUB_PROJECT_ID=your_project_id_here
```

### Step 3: Run the Backend
```bash
python -m app.main
```

Or with Uvicorn directly:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The server will start at:
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📝 How to Get GitHub Credentials

### Get GitHub Token
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Select scopes: `repo`, `project`, `read:org`
4. Copy token and paste into `.env`

### Get Project ID
1. Open your GitHub Project V2
2. URL format: `github.com/orgs/YOUR_ORG/projects/123`
3. The `123` is your Project ID

### Get Field IDs
Use GraphQL Explorer:
1. Visit: https://api.github.com/graphql
2. Authenticate with your token
3. Run this query (replace YOUR_PROJECT_ID):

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
            }
          }
        }
      }
    }
  }
}
```

## 🎯 Next: Frontend Setup

### In a NEW terminal window:

```bash
cd /home/diya-chheble/Experiment/TicketCreation/frontend
npm install
npm run dev
```

The frontend will open at: http://localhost:3000

## 📚 Documentation Files

- `README.md` - Main project documentation
- `QUICKSTART.md` - 5-minute quick start
- `backend/README.md` - Backend API reference
- `frontend/README.md` - Frontend component guide

## 🔍 Common Commands

### Backend Terminal
```bash
# Activate environment
source venv/bin/activate

# Run server
python -m app.main

# Run tests
pytest

# Deactivate environment
deactivate
```

### Frontend Terminal
```bash
# Install dependencies
npm install

# Run development server
npm run dev

# Build for production
npm run build

# Lint code
npm run lint
```

## ✅ Testing

Once everything is running:

1. Open http://localhost:3000 in browser
2. Download the ticket template
3. Create a test Excel file
4. Upload and test with DRY RUN mode
5. Check results in logs

## 🆘 Troubleshooting

**Error: "port 8000 already in use"**
```bash
# Use different port
uvicorn app.main:app --port 8001
```

**Error: "module not found"**
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

**Frontend can't connect to API**
- Check backend is running on port 8000
- Check CORS settings in backend/.env
- Check firewall/network settings

---

**Setup complete! 🎉 You're ready to automate GitHub tickets!**
