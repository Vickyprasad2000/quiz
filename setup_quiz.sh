#!/bin/bash

echo "🚀 Setting up Quiz Application..."
echo "=================================="

# Create directory structure
echo "📁 Creating directories..."
mkdir -p app/core
mkdir -p app/db
mkdir -p app/models
mkdir -p app/schemas
mkdir -p app/routers
mkdir -p app/static/css
mkdir -p app/static/js
mkdir -p app/templates

# Create __init__.py files
echo "📝 Creating __init__.py files..."
touch app/__init__.py
touch app/core/__init__.py
touch app/db/__init__.py
touch app/models/__init__.py
touch app/schemas/__init__.py
touch app/routers/__init__.py

echo "✅ Directory structure created!"
echo ""
echo "Now run: python create_files.py"
