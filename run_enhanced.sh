#!/bin/bash

# Shabakawy Enhanced v3.0.0 Launcher
# Professional Network Security Monitor

cd "$(dirname "$0")"

USE_VENV=0
if [ -d "venv" ] && [ -f "venv/bin/activate" ]; then
    USE_VENV=1
fi

if [ "$USE_VENV" -eq 1 ]; then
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

# Check if app is built
if [ ! -d "build" ]; then
    echo "Building application..."
    npm run build
fi

# Start the application
echo "Starting Shabakawy Enhanced v3.0.0..."
echo "شبكتك في الحفظ والصون - Your Network in Safety and Protection"
echo ""

# Start Python backend
echo "Starting Python backend server..."
$PY_CMD src/backend_server.py &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Start Electron app
echo "Starting Electron application..."
npm run electron

# Cleanup
echo "Shutting down backend server..."
kill $BACKEND_PID 2>/dev/null || true

echo "Shabakawy Enhanced has been closed."
