#!/bin/bash
# ============================================
# Indian Scam Detector - Fine-tuning Script
# Model: SmolLM-135M-Instruct
# Method: LoRA fine-tuning with llama.cpp
# ============================================

set -e

echo "=========================================="
echo "Indian Scam Detector - Training"
echo "Model: SmolLM-135M-Instruct"
echo "=========================================="

# Configuration
MODEL_BASE="/content/llama.cpp/models/SmolLM-135M.Q4_K_M.gguf"
TRAIN_DATA="/content/indian-scam-detector/data/scam_train.txt"
LORA_OUT="/content/indian-scam-detector/models/scam_lora.gguf"
CHECKPOINT_DIR="/content/indian-scam-detector/models/checkpoints"

# Create directories
mkdir -p $(dirname $LORA_OUT)
mkdir -p $CHECKPOINT_DIR

# Set CUDA paths
export PATH=/usr/local/cuda-12.4/bin:$PATH
export LD_LIBRARY_PATH=/usr/local/cuda-12.4/lib64:$LD_LIBRARY_PATH

cd /content/llama.cpp

echo ""
echo "Starting fine-tuning..."
echo "Model: $MODEL_BASE"
echo "Data: $TRAIN_DATA"
echo ""

# Fine-tune command optimized for T4 GPU
# Using smaller batch size and context for T4 memory constraints
./finetune \
    --model-base "$MODEL_BASE" \
    --train-data "$TRAIN_DATA" \
    --lora-out "$LORA_OUT" \
    --save-every 50 \
    --sample-start "<|im_end|>" \
    --ctx 256 \
    --batch 2 \
    --grad-acc 4 \
    --adam-iter 1000 \
    --adam-alpha 0.0003 \
    --lora-r 8 \
    --lora-alpha 16 \
    --rope-freq-base 10000 \
    --use-flash \
    --use-checkpointing \
    --threads 4

echo ""
echo "=========================================="
echo "TRAINING COMPLETE!"
echo "LoRA saved: $LORA_OUT"
echo "=========================================="
