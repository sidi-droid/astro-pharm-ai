#!/bin/bash

# One-Command Startup Script for AstroPharm AI
# This script starts both backend and frontend automatically

set -e

echo "🚀 Starting AstroPharm AI..."
echo "================================"
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
BACKEND_DIR="$SCRIPT_DIR/backend"
FRONTEND_DIR="/Users/siddhantamin/Downloads/astro-pharm-stability-main"

# Check if model file exists
if [ ! -f "$SCRIPT_DIR/stability_model.pkl" ]; then
    echo -e "${RED}❌ ERROR: stability_model.pkl not found!${NC}"
    echo "   Please ensure the model file is in: $SCRIPT_DIR"
    exit 1
fi

# Find Python with RDKit
PYTHON_CMD=""
RDKIT_FOUND=false

# Try anaconda Python first
if [ -f "/opt/anaconda3/bin/python3" ]; then
    /opt/anaconda3/bin/python3 -c "from rdkit import Chem" 2>/dev/null
    if [ $? -eq 0 ]; then
        PYTHON_CMD="/opt/anaconda3/bin/python3"
        RDKIT_FOUND=true
        echo -e "${GREEN}✅ Using Anaconda Python (RDKit available)${NC}"
    fi
fi

# Try conda base Python
if [ "$RDKIT_FOUND" = false ] && command -v conda &> /dev/null; then
    CONDA_PYTHON=$(conda info --base)/bin/python3
    if [ -f "$CONDA_PYTHON" ]; then
        $CONDA_PYTHON -c "from rdkit import Chem" 2>/dev/null
        if [ $? -eq 0 ]; then
            PYTHON_CMD="$CONDA_PYTHON"
            RDKIT_FOUND=true
            echo -e "${GREEN}✅ Using Conda Python (RDKit available)${NC}"
        fi
    fi
fi

if [ "$RDKIT_FOUND" = false ]; then
    echo -e "${YELLOW}⚠️  RDKit not found. Attempting installation...${NC}"
    
    # Try to install in venv
    if [ ! -d "$BACKEND_DIR/venv" ]; then
        python3 -m venv "$BACKEND_DIR/venv"
    fi
    
    source "$BACKEND_DIR/venv/bin/activate"
    pip install --upgrade pip setuptools wheel --quiet
    pip install -r "$BACKEND_DIR/requirements.txt" --quiet
    
    # Try pip install for RDKit
    pip install rdkit-pypi --quiet 2>/dev/null || {
        echo -e "${RED}❌ RDKit installation needs conda${NC}"
        echo "   Please run: conda install -c conda-forge rdkit"
        echo "   Then run this script again"
        exit 1
    }
    
    python3 -c "from rdkit import Chem" 2>/dev/null
    if [ $? -eq 0 ]; then
        PYTHON_CMD="python3"
        RDKIT_FOUND=true
        echo -e "${GREEN}✅ RDKit installed${NC}"
    else
        echo -e "${RED}❌ RDKit installation failed${NC}"
        echo "   Please install: conda install -c conda-forge rdkit"
        exit 1
    fi
fi

# Install/upgrade backend dependencies
echo "📦 Installing/updating backend dependencies..."
$PYTHON_CMD -m pip install --upgrade pip setuptools wheel --quiet 2>/dev/null || true
$PYTHON_CMD -m pip install fastapi 'uvicorn[standard]' pydantic "numpy<2.0" scikit-learn joblib shap python-multipart requests --quiet 2>&1 | tail -3 || true

# Check frontend
if [ ! -d "$FRONTEND_DIR" ]; then
    echo -e "${RED}❌ Frontend directory not found at: $FRONTEND_DIR${NC}"
    exit 1
fi

if [ ! -d "$FRONTEND_DIR/node_modules" ]; then
    echo "📦 Installing frontend dependencies..."
    cd "$FRONTEND_DIR"
    npm install --silent
    cd "$SCRIPT_DIR"
fi

echo ""
echo -e "${GREEN}✅ All dependencies ready!${NC}"
echo ""
echo "Starting services..."
echo ""

# Kill any existing processes on ports 8000 and 8080
echo "🧹 Cleaning up existing processes..."
if command -v lsof &> /dev/null; then
    lsof -ti:8000 | xargs kill -9 2>/dev/null || true
    lsof -ti:8080 | xargs kill -9 2>/dev/null || true
else
    pkill -f "uvicorn main:app" 2>/dev/null || true
    pkill -f "vite" 2>/dev/null || true
fi
sleep 2

# Start backend in background
cd "$BACKEND_DIR"
echo "🔧 Starting backend on http://localhost:8000..."

# Validate backend code first
echo "   Validating backend code..."
$PYTHON_CMD -c "import sys; sys.path.insert(0, '.'); from main import app" > /tmp/backend_validation.log 2>&1
if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Backend code has errors:${NC}"
    cat /tmp/backend_validation.log | head -10
    exit 1
fi

# Start uvicorn server
$PYTHON_CMD -m uvicorn main:app --reload --port 8000 --host 0.0.0.0 > "$SCRIPT_DIR/backend.log" 2>&1 &
BACKEND_PID=$!
cd "$SCRIPT_DIR"

# Wait for backend to start
echo "   Waiting for backend to initialize..."
sleep 6

# Check if backend process is still running
if ! kill -0 $BACKEND_PID 2>/dev/null; then
    echo -e "${RED}❌ Backend process died. Checking logs...${NC}"
    tail -30 "$SCRIPT_DIR/backend.log"
    exit 1
fi

# Verify backend is responding
echo "   Verifying backend is responding..."
MAX_RETRIES=15
RETRY_COUNT=0
while [ $RETRY_COUNT -lt $MAX_RETRIES ]; do
    if curl -s http://localhost:8000/health > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Backend is running and responding${NC}"
        break
    fi
    RETRY_COUNT=$((RETRY_COUNT + 1))
    if [ $RETRY_COUNT -eq $MAX_RETRIES ]; then
        echo -e "${RED}❌ Backend not responding after $MAX_RETRIES attempts${NC}"
        echo "Checking logs..."
        tail -30 "$SCRIPT_DIR/backend.log"
        kill $BACKEND_PID 2>/dev/null
        exit 1
    fi
    sleep 1
done

# Start frontend in background
cd "$FRONTEND_DIR"
echo "🎨 Starting frontend on http://localhost:8080..."

# Check if npm is available
if ! command -v npm &> /dev/null; then
    echo -e "${RED}❌ npm not found. Please install Node.js${NC}"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

npm run dev > "$SCRIPT_DIR/frontend.log" 2>&1 &
FRONTEND_PID=$!
cd "$SCRIPT_DIR"

# Wait for frontend to start
echo "   Waiting for frontend to start..."
sleep 5

# Check if frontend started
if ! kill -0 $FRONTEND_PID 2>/dev/null; then
    echo -e "${RED}❌ Frontend failed to start. Checking logs...${NC}"
    tail -30 "$SCRIPT_DIR/frontend.log"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

echo -e "${GREEN}✅ Frontend is running${NC}"

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "Stopping services..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    wait $BACKEND_PID 2>/dev/null
    wait $FRONTEND_PID 2>/dev/null
    echo "✅ Services stopped"
    exit 0
}

trap cleanup SIGINT SIGTERM

echo ""
echo "================================"
echo -e "${GREEN}✅ AstroPharm AI is running!${NC}"
echo "================================"
echo ""
echo "📍 Frontend: http://localhost:8080"
echo "📍 Backend API: http://localhost:8000"
echo "📍 API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop both services"
echo ""

# Wait for both processes
wait

