#!/bin/bash

echo "========================================"
echo "  AI Room Enhancement Tool - Setup"
echo "========================================"
echo ""

# Check Python installation
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed!"
    echo "Please install Python 3.8+ from https://www.python.org/downloads/"
    exit 1
fi

python3 --version
echo "✅ Python found"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ -d "venv" ]; then
    echo "⚠️  Virtual environment already exists. Skipping..."
else
    python3 -m venv venv
    echo "✅ Virtual environment created"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✅ Activated"
echo ""

# Create .env file
echo "Creating configuration file..."
if [ -f ".env" ]; then
    echo "⚠️  .env file already exists. Skipping..."
else
    cp .env.example .env
    echo "✅ Configuration file created"
fi
echo ""

# Install requirements
echo "Installing required packages..."
echo "⏳ This may take 5-10 minutes (downloading ~2GB)..."
echo ""

python3 -m pip install --upgrade pip
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ All packages installed successfully!"
else
    echo ""
    echo "❌ Installation failed. Please check the errors above."
    exit 1
fi

echo ""

# Create necessary folders
echo "Creating necessary folders..."
mkdir -p uploads output templates static
echo "✅ Folders ready"
echo ""

# Run test
echo "Running system check..."
echo ""
python3 test_setup.py
echo ""

echo "========================================"
echo "  🎉 Setup Complete!"
echo "========================================"
echo ""
echo "To start the application:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Run: python3 app.py"
echo "  3. Open browser to http://localhost:5000"
echo ""
read -p "Would you like to start the application now? (y/n) " -n 1 -r
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    echo "🚀 Starting AI Room Enhancement Tool..."
    echo ""
    python3 app.py
else
    echo ""
    echo "You can start the app anytime by running: python3 app.py"
fi

echo ""
