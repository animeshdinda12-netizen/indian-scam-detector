#!/bin/bash
# ============================================
# Indian Scam Detector - Master Runner
# Runs all steps in sequence
# ============================================

set -e

echo "=========================================="
echo "INDIAN SCAM DETECTOR - MASTER RUNNER"
echo "Model: SmolLM-135M-Instruct"
echo "=========================================="

# Configuration
GITHUB_TOKEN="${GITHUB_TOKEN}"
GITHUB_REPO="${GITHUB_REPO:-your-username/indian-scam-detector}"
BRANCH="main"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_step() {
    echo -e "${GREEN}[STEP]${NC} $1"
}

print_info() {
    echo -e "${YELLOW}[INFO]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if running on Colab
if [ ! -d "/content" ]; then
    print_error "This script must be run on Google Colab!"
    exit 1
fi

cd /content

# Clone repo if not exists
if [ ! -d "indian-scam-detector" ]; then
    print_step "Cloning repository..."
    git clone https://github.com/$GITHUB_REPO.git indian-scam-detector
fi

cd indian-scam-detector

# Configure git
if [ -n "$GITHUB_TOKEN" ]; then
    git config --global user.email "colab@runner.ai"
    git config --global user.name "Colab Runner"
    git remote set-url origin https://$GITHUB_TOKEN@github.com/$GITHUB_REPO.git
fi

# Run all steps
print_step "Step 1/5: Setting up Colab environment..."
if ! command -v ./scripts/01_setup_colab.sh &> /dev/null; then
    bash scripts/01_setup_colab.sh
else
    print_info "Colab already set up, skipping..."
fi

print_step "Step 2/5: Downloading SmolLM-135M model..."
bash scripts/02_download_model.sh

print_step "Step 3/5: Preparing training dataset..."
python scripts/03_prepare_dataset.py

print_step "Step 4/5: Training model (LoRA fine-tuning)..."
bash scripts/03_train.sh

print_step "Step 5/5: Merging model..."
bash scripts/04_merge.sh

# Push changes to GitHub
if [ -n "$GITHUB_TOKEN" ]; then
    print_step "Pushing to GitHub..."
    git add .
    git commit -m "Training complete - $(date '+%Y-%m-%d %H:%M:%S')"
    git push origin $BRANCH
fi

echo ""
echo "=========================================="
echo "ALL STEPS COMPLETE!"
echo "=========================================="
echo ""
echo "Model location: /content/indian-scam-detector/models/"
echo "Trained model: indian_scam_detector.gguf"
echo ""
echo "To test the model:"
echo "  python scripts/05_playground.py"
echo ""
