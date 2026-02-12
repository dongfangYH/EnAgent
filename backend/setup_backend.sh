#!/bin/bash

# Backend Development Environment Activation Script
# Usage: bash setup_backend.sh

set -e

echo "🚀 English Agent Backend Setup"
echo "================================"
echo ""

# Step 1: Check Python
echo "✓ Checking Python..."
PYTHON_VERSION=$(python --version 2>&1)
echo "  $PYTHON_VERSION"
echo ""

# Step 2: Create virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python -m venv venv
    echo "  ✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi
echo ""

# Step 3: Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate
echo "  ✓ Activated"
echo ""

# Step 4: Upgrade pip
echo "📥 Upgrading pip, setuptools, wheel..."
pip install --upgrade pip setuptools wheel > /dev/null 2>&1
echo "  ✓ Upgraded"
echo ""

# Step 5: Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt > /dev/null 2>&1
echo "  ✓ Dependencies installed"
echo ""

# Step 6: Create .env if not exists
if [ ! -f ".env" ]; then
    echo "🔐 Creating .env file..."
    cp .env.example .env
    echo "  ✓ .env created (update with your API key)"
    echo "  📝 Edit .env: nano .env"
else
    echo "✓ .env file already exists"
fi
echo ""

# Step 7: Summary
echo "================================"
echo "✅ Setup Complete!"
echo ""
echo "Next steps:"
echo "1. Configure your API key:"
echo "   nano .env"
echo ""
echo "2. Start PostgreSQL:"
echo "   sudo service postgresql start"
echo ""
echo "3. Run the backend:"
echo "   python main.py"
echo ""
echo "4. API will be available at:"
echo "   http://localhost:8000"
echo ""
echo "For full documentation, see: ../BACKEND_SETUP.md"
echo ""
