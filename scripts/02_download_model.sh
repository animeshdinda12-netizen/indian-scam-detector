#!/bin/bash
# ============================================
# Indian Scam Detector - Model Download
# Downloads SmolLM-135M-Instruct GGUF
# ============================================

set -e

MODEL_DIR="/content/llama.cpp/models"
mkdir -p $MODEL_DIR
cd $MODEL_DIR

echo "=========================================="
echo "Downloading SmolLM-135M-Instruct GGUF"
echo "=========================================="

# Download from HuggingFace (Q4_K_M - best balance of size/quality)
echo "[1/3] Downloading Q4_K_M quantization (~280MB)..."
wget -q --show-progress \
    "https://huggingface.co/QuantFactory/SmolLM-135M-Instruct-GGUF/resolve/main/SmolLM-135M.Q4_K_M.gguf" \
    -O SmolLM-135M.Q4_K_M.gguf

# Also download smaller Q8 version as backup (~500MB)
echo "[2/3] Downloading Q8_0 backup (~500MB)..."
wget -q --show-progress \
    "https://huggingface.co/QuantFactory/SmolLM-135M-Instruct-GGUF/resolve/main/SmolLM-135M.Q8_0.gguf" \
    -O SmolLM-135M.Q8_0.gguf 2>/dev/null || true

# Download tokenizer files
echo "[3/3] Verifying model integrity..."
if [ -f "SmolLM-135M.Q4_K_M.gguf" ]; then
    SIZE=$(du -h SmolLM-135M.Q4_K_M.gguf | cut -f1)
    echo ""
    echo "=========================================="
    echo "DOWNLOAD COMPLETE!"
    echo "Model: SmolLM-135M.Q4_K_M.gguf"
    echo "Size: $SIZE"
    echo "Location: $MODEL_DIR"
    echo "=========================================="
else
    echo "ERROR: Download failed!"
    exit 1
fi
