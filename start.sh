#!/bin/bash

# Quick start script for development

echo "🚀 Starting GitHub Ticket Automation System..."
echo ""

# Check if we're in the right directory
if [ ! -f "setup.sh" ]; then
    echo "❌ Please run this script from the project root directory"
    exit 1
fi

# Function to start backend
start_backend() {
    echo "Starting Backend..."
    cd backend
    source venv/bin/activate
    python -m app.main
}

# Function to start frontend
start_frontend() {
    echo "Starting Frontend..."
    cd frontend
    npm run dev
}

# Check arguments
if [ "$1" == "backend" ]; then
    start_backend
elif [ "$1" == "frontend" ]; then
    start_frontend
elif [ "$1" == "both" ] || [ -z "$1" ]; then
    echo "Starting both services..."
    # Start backend in background
    (start_backend) &
    BACKEND_PID=$!
    
    sleep 3
    
    # Start frontend in foreground
    start_frontend
    
    # Kill backend on exit
    trap "kill $BACKEND_PID" EXIT
else
    echo "Usage: ./start.sh [backend|frontend|both]"
    echo ""
    echo "Examples:"
    echo "  ./start.sh backend    - Start only backend"
    echo "  ./start.sh frontend   - Start only frontend"
    echo "  ./start.sh both       - Start both (default)"
fi
