#!/bin/bash

# GitHub Ticket Automation System - Setup Script
# This script sets up the entire project for development

set -e

echo "🚀 GitHub Ticket Automation System - Setup"
echo "==========================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Python
echo -e "${BLUE}Checking Python installation...${NC}"
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi
echo -e "${GREEN}✓ Python $(python3 --version | cut -d' ' -f2)${NC}"
echo ""

# Check Node.js
echo -e "${BLUE}Checking Node.js installation...${NC}"
if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found. Please install Node.js 16+"
    exit 1
fi
echo -e "${GREEN}✓ Node $(node --version)${NC}"
echo ""

# Setup Backend
echo -e "${BLUE}Setting up Backend...${NC}"
cd backend

echo "Creating virtual environment..."
python3 -m venv venv

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo "Copying environment template..."
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo -e "${YELLOW}⚠️  Created .env file. Please edit with your GitHub credentials${NC}"
fi

echo -e "${GREEN}✓ Backend setup complete${NC}"
echo ""

# Setup Frontend
cd ../frontend
echo -e "${BLUE}Setting up Frontend...${NC}"

echo "Installing Node dependencies..."
npm install

echo "Copying environment template..."
if [ ! -f ".env" ]; then
    cp .env.example .env
fi

echo -e "${GREEN}✓ Frontend setup complete${NC}"
echo ""

# Summary
echo -e "${GREEN}==========================================="
echo "✓ Setup complete!"
echo "==========================================${NC}"
echo ""
echo -e "${BLUE}📝 Next steps:${NC}"
echo ""
echo "1. Configure GitHub credentials:"
echo "   - Edit: backend/.env"
echo "   - Set GITHUB_TOKEN, PROJECT_ID, etc."
echo ""
echo "2. Start Backend (from backend/ directory):"
echo "   source venv/bin/activate"
echo "   python -m app.main"
echo ""
echo "3. Start Frontend (from frontend/ directory):"
echo "   npm run dev"
echo ""
echo "4. Open browser: http://localhost:3000"
echo ""
echo -e "${BLUE}📚 Documentation:${NC}"
echo "   - Main: README.md"
echo "   - Backend: backend/README.md"
echo "   - Frontend: frontend/README.md"
echo ""
