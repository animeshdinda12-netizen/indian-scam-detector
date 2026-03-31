#!/bin/bash
# Indian Scam Detector - Colab Setup Script
# Builds llama.cpp with CUDA support for T4 GPU

set -e

echo "=========================================="
echo "Setting up llama.cpp for Colab (T4 GPU)"
echo "=========================================="

# Install build dependencies
echo "[1/5] Installing dependencies..."
apt-get update -qq
apt-get install -y -qq build-essential cmake cuda-nvcc git wget curl

# Clone llama.cpp
echo "[2/5] Cloning llama.cpp..."
cd /content
git clone https://github.com/ggerganov/llama.cpp.git
cd llama.cpp

# Create build directory
echo "[3/5] Configuring build..."
mkdir -p build && cd build

# Build with CUDA for T4
echo "[4/5] Building with CUDA support..."
cmake .. -DLLAMA_CUBLAS=ON \
         -DCMAKE_CUDA_COMPILER=/usr/local/cuda/bin/nvcc \
         -DCMAKE_BUILD_TYPE=Release

cmake --build . --config Release -j$(nproc)

# Copy binaries to convenient location
echo "[5/5] Copying binaries..."
cp bin/* /content/llama.cpp/

echo ""
echo "=========================================="
echo "Setup complete! Binaries available at:"
echo "/content/llama.cpp/build/bin/"
echo "=========================================="
