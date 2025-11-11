#!/bin/bash

# Setup script for Python backend dependencies
# This script ensures all build dependencies are installed before installing requirements

set -e  # Exit on error

echo "🔧 Setting up Python backend dependencies..."
echo ""

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Show Python version
PYTHON_VERSION=$(python3 --version)
echo "✅ Found: $PYTHON_VERSION"
echo ""

# Upgrade pip, setuptools, and wheel first
echo "📦 Upgrading pip, setuptools, and wheel..."
python3 -m pip install --upgrade --user pip setuptools wheel || {
    echo "⚠️  User installation failed, trying system-wide..."
    python3 -m pip install --upgrade pip setuptools wheel
}

# Install build dependencies (if on Linux)
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo ""
    echo "🔨 Checking for system build dependencies..."
    
    # Check for gcc
    if ! command -v gcc &> /dev/null; then
        echo "❌ gcc not found!"
        echo ""
        echo "Please install build tools:"
        if [ -f /etc/fedora-release ] || [ -f /etc/redhat-release ]; then
            echo "   sudo dnf install gcc python3-devel"
        elif [ -f /etc/debian_version ]; then
            echo "   sudo apt-get install build-essential python3-dev"
        fi
        echo ""
        echo "Or run: ./install-deps.sh"
        exit 1
    else
        echo "✅ gcc found: $(gcc --version | head -n1)"
    fi
fi

echo ""
echo "📥 Installing Python packages from requirements.txt..."
echo ""

# Try user installation first, fall back to system
python3 -m pip install --user -r requirements.txt || {
    echo ""
    echo "⚠️  User installation failed, trying system-wide..."
    python3 -m pip install -r requirements.txt
}

echo ""
echo "✅ All dependencies installed successfully!"
echo ""
echo "🚀 You can now run the backend with:"
echo "   python3 app.py"

