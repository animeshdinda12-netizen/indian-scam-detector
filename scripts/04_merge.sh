#!/bin/bash
# ============================================
# Indian Scam Detector - Merge LoRA Script
# Combines LoRA adapter with base model
# ============================================

set -e

echo "=========================================="
echo "Indian Scam Detector - Merging Model"
echo "=========================================="

# Configuration
MODEL_BASE="/content/llama.cpp/models/SmolLM-135M.Q4_K_M.gguf"
LORA_PATH="/content/indian-scam-detector/models/scam_lora.gguf"
OUTPUT_PATH="/content/indian-scam-detector/models/indian_scam_detector.gguf"

# Set CUDA paths
export PATH=/usr/local/cuda-12.4/bin:$PATH
export LD_LIBRARY_PATH=/usr/local/cuda-12.4/lib64:$LD_LIBRARY_PATH

cd /content/llama.cpp

echo "Base Model: $MODEL_BASE"
echo "LoRA: $LORA_PATH"
echo "Output: $OUTPUT_PATH"
echo ""

# Check if files exist
if [ ! -f "$MODEL_BASE" ]; then
    echo "ERROR: Base model not found: $MODEL_BASE"
    exit 1
fi

if [ ! -f "$LORA_PATH" ]; then
    echo "ERROR: LoRA not found: $LORA_PATH"
    echo "Please run training first!"
    exit 1
fi

echo "Merging LoRA with base model..."

# Merge LoRA into base model
./export-lora \
    --model-base "$MODEL_BASE" \
    --lora "$LORA_PATH" \
    --model-out "$OUTPUT_PATH"

echo ""
echo "=========================================="
echo "MERGE COMPLETE!"
echo "Final model: $OUTPUT_PATH"
echo ""
echo "Model ready for inference!"
echo "=========================================="
