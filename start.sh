#!/bin/bash

# Vibenity Startup Script
# This script helps start all services

echo "🚀 Starting Vibenity Data Visualization System..."
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 14 or higher."
    exit 1
fi

# Check if npm is installed
if ! command -v npm &> /dev/null; then
    echo "❌ npm is not installed. Please install npm."
    exit 1
fi

echo "✅ Prerequisites check passed"
echo ""

# Function to check if a port is in use
check_port() {
    if lsof -Pi :$1 -sTCP:LISTEN -t >/dev/null 2>&1 ; then
        return 0
    else
        return 1
    fi
}

# Check ports
if check_port 5000; then
    echo "⚠️  Port 5000 is already in use. Python backend may already be running."
fi

if check_port 3001; then
    echo "⚠️  Port 3001 is already in use. Node.js backend may already be running."
fi

if check_port 3000; then
    echo "⚠️  Port 3000 is already in use. Frontend may already be running."
fi

echo ""
echo "📋 Setup Instructions:"
echo ""
echo "1. Start Python Backend (Terminal 1):"
echo "   cd backend/python"
echo "   pip install -r requirements.txt"
echo "   python app.py"
echo ""
echo "2. Start Node.js Backend (Terminal 2):"
echo "   cd backend/node"
echo "   npm install"
echo "   npm start"
echo ""
echo "3. Start Frontend (Terminal 3):"
echo "   cd frontend"
echo "   npm install"
echo "   npm run dev"
echo ""
echo "🌐 Once all services are running:"
echo "   - Frontend: http://localhost:3000"
echo "   - Node.js API: http://localhost:3001"
echo "   - Python API: http://localhost:5000"
echo ""

