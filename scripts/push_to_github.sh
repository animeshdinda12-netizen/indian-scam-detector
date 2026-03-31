#!/bin/bash
# ============================================
# Indian Scam Detector - Git Push Script
# Push trained models and results to GitHub
# ============================================

set -e

echo "=========================================="
echo "Git Push - Indian Scam Detector"
echo "=========================================="

# Get credentials from environment or input
GITHUB_TOKEN=${1:-$GITHUB_TOKEN}
GITHUB_REPO=${2:-$GITHUB_REPO}

if [ -z "$GITHUB_TOKEN" ]; then
    echo "Error: GitHub token required"
    echo "Usage: bash push_to_github.sh <TOKEN> <REPO>"
    echo "Or set GITHUB_TOKEN environment variable"
    exit 1
fi

if [ -z "$GITHUB_REPO" ]; then
    echo "Error: GitHub repo required"
    echo "Usage: bash push_to_github.sh <TOKEN> <REPO>"
    echo "Or set GITHUB_REPO environment variable"
    exit 1
fi

cd /content/indian-scam-detector

# Configure git
git config --global user.email "colab@ai-assistant.dev"
git config --global user.name "AI Assistant"

# Set remote with token
git remote set-url origin https://$GITHUB_TOKEN@github.com/$GITHUB_REPO.git

# Add all changes
git add .

# Commit with timestamp
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')
git commit -m "Indian Scam Detector - Model trained on $TIMESTAMP"

# Push
git push origin main

echo ""
echo "=========================================="
echo "PUSH COMPLETE!"
echo "Repository: https://github.com/$GITHUB_REPO"
echo "=========================================="
