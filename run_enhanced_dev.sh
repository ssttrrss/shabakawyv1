#!/bin/bash

# Shabakawy Enhanced v3.0.0 Development Launcher

cd "$(dirname "$0")"

USE_VENV=0
if [ -d "venv" ] && [ -f "venv/bin/activate" ]; then
    USE_VENV=1
fi

# Check for existing processes and kill them
echo "Checking for existing processes..."
pkill -f "python.*backend_server" 2>/dev/null || true
pkill -f "npm.*start" 2>/dev/null || true

# Wait a moment for processes to terminate
sleep 2

if [ "$USE_VENV" -eq 1 ]; then
  # Activate virtual environment
  . venv/bin/activate
  PY_CMD="python"
else
  echo "Warning: Virtual environment not found; using system Python"
  PY_CMD="python3"
fi

# Check if Node.js dependencies are installed
if [ ! -d "node_modules" ]; then
    echo "Installing Node.js dependencies..."
    npm install
fi

echo "Starting Shabakawy Enhanced v3.0.0 in development mode..."
echo "شبكتك في الحفظ والصون - Your Network in Safety and Protection"
echo ""

# Start Python backend
echo "Starting Python backend server..."
$PY_CMD src/backend_server.py &
BACKEND_PID=$!

# Wait for backend to start
echo "Waiting for backend server to start..."
sleep 5

# Check if backend is running
if ! curl -s http://localhost:5000/api/health >/dev/null 2>&1; then
    echo "Warning: Backend server may not be responding properly"
    echo "Continuing with frontend startup..."
fi

# Start development mode
echo "Starting development server..."
npm run electron-dev &
FRONTEND_PID=$!

# Wait for frontend to start
echo "Waiting for frontend server to start..."
sleep 10

# Check if frontend is running
if ! curl -s http://localhost:3000 >/dev/null 2>&1; then
    echo "Warning: Frontend server may not be responding properly"
fi

echo ""
echo "🚀 Development servers started!"
echo "• Backend API: http://localhost:5000"
echo "• Frontend UI: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop all servers"

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "Shutting down servers..."
    kill $BACKEND_PID 2>/dev/null || true
    kill $FRONTEND_PID 2>/dev/null || true
    pkill -f "python.*backend_server" 2>/dev/null || true
    pkill -f "npm.*start" 2>/dev/null || true
    echo "Development session ended."
    exit 0
}

# Set trap to cleanup on exit
trap cleanup SIGINT SIGTERM

# Wait for user to stop
wait
