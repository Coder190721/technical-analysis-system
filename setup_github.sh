#!/bin/bash

# GitHub Repository Setup Script for Technical Analysis System
# This script helps you set up the repository on GitHub

echo "🚀 Setting up Technical Analysis System Repository"
echo "=================================================="

# Check if git is configured
if ! git config user.name > /dev/null 2>&1; then
    echo "❌ Git is not configured. Please run:"
    echo "   git config --global user.name 'Your Name'"
    echo "   git config --global user.email 'your.email@example.com'"
    exit 1
fi

echo "✅ Git is configured"

# Check if we're in a git repository
if [ ! -d ".git" ]; then
    echo "❌ Not in a git repository. Please run 'git init' first"
    exit 1
fi

echo "✅ Git repository initialized"

# Check if we have a remote
if ! git remote get-url origin > /dev/null 2>&1; then
    echo ""
    echo "📝 To connect to GitHub, run these commands:"
    echo ""
    echo "1. Create a new repository on GitHub:"
    echo "   - Go to https://github.com/new"
    echo "   - Repository name: technical-analysis-system"
    echo "   - Description: A comprehensive technical analysis tool for stocks and commodities"
    echo "   - Make it public or private"
    echo "   - Don't initialize with README (we already have one)"
    echo ""
    echo "2. Connect your local repository to GitHub:"
    echo "   git remote add origin https://github.com/YOUR_USERNAME/technical-analysis-system.git"
    echo "   git branch -M main"
    echo "   git push -u origin main"
    echo ""
    echo "3. Or if you prefer SSH:"
    echo "   git remote add origin git@github.com:YOUR_USERNAME/technical-analysis-system.git"
    echo "   git branch -M main"
    echo "   git push -u origin main"
    echo ""
else
    echo "✅ Remote origin is configured"
    echo "Current remote URL: $(git remote get-url origin)"
fi

echo ""
echo "📊 Repository Status:"
echo "===================="
git status

echo ""
echo "📁 Files in repository:"
echo "======================="
ls -la

echo ""
echo "🎯 Next Steps:"
echo "=============="
echo "1. Test the system: python3 simple_analyzer.py AAPL"
echo "2. Push to GitHub: git push origin main"
echo "3. Create releases on GitHub"
echo "4. Share with the community!"

echo ""
echo "✅ Repository setup complete!"
