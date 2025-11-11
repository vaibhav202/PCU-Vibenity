#!/bin/bash

# Quick dependency installer for Fedora/RHEL systems
# This script installs system dependencies needed for Python package compilation

echo "🔧 Installing system dependencies for Python backend..."

# Detect OS
if [ -f /etc/fedora-release ] || [ -f /etc/redhat-release ]; then
    echo "📦 Detected Fedora/RHEL - Installing dependencies..."
    sudo dnf install -y gcc python3-devel python3-pip
elif [ -f /etc/debian_version ]; then
    echo "📦 Detected Debian/Ubuntu - Installing dependencies..."
    sudo apt-get update
    sudo apt-get install -y build-essential python3-dev python3-pip
elif [[ "$OSTYPE" == "darwin"* ]]; then
    echo "📦 Detected macOS - Checking Xcode Command Line Tools..."
    if ! xcode-select -p &> /dev/null; then
        echo "⚠️  Xcode Command Line Tools not found. Installing..."
        xcode-select --install
    else
        echo "✅ Xcode Command Line Tools already installed"
    fi
else
    echo "⚠️  Unknown OS. Please install build tools manually:"
    echo "   - gcc compiler"
    echo "   - python3-dev/python3-devel"
    exit 1
fi

echo ""
echo "✅ System dependencies installed!"
echo "📥 Now run: ./setup.sh or pip install -r requirements.txt"

