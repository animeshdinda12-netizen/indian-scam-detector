#!/bin/bash
# ============================================
# Indian Scam Detector - Colab Setup Script
# Model: SmolLM-135M-Instruct
# GPU: NVIDIA T4 (Colab Free Tier)
# ============================================

set -e

echo "=========================================="
echo "Indian Scam Detector - Colab Setup"
echo "Model: SmolLM-135M-Instruct"
echo "=========================================="

# Step 1: Install system dependencies
echo "[1/6] Installing system dependencies..."
apt-get update -qq
apt-get install -y -qq build-essential cmake git wget curl lsb-release software-properties-common

# Step 2: Install CUDA if not present
echo "[2/6] Setting up CUDA toolkit..."
if ! command -v nvcc &> /dev/null; then
    wget -q https://developer.download.nvidia.com/compute/cuda/repos/debian12/x86_64/cuda-keyring_1.1-1_all.deb
    dpkg -i cuda-keyring_1.1-1_all.deb
    apt-get update -qq
    apt-get install -y -qq cuda-toolkit-12-4
    export PATH=/usr/local/cuda-12.4/bin:$PATH
    export LD_LIBRARY_PATH=/usr/local/cuda-12.4/lib64:$LD_LIBRARY_PATH
fi

# Step 3: Clone llama.cpp
echo "[3/6] Cloning llama.cpp..."
cd /content
if [ -d "llama.cpp" ]; then
    echo "llama.cpp already exists, pulling latest..."
    cd llama.cpp && git pull
else
    git clone https://github.com/ggerganov/llama.cpp.git
fi

# Step 4: Build llama.cpp with CUDA
echo "[4/6] Building llama.cpp with CUDA (T4 optimized)..."
cd /content/llama.cpp
mkdir -p build && cd build
cmake .. -DLLAMA_CUBLAS=ON \
         -DCMAKE_CUDA_COMPILER=/usr/local/cuda-12.4/bin/nvcc \
         -DCMAKE_BUILD_TYPE=Release \
         -DLLAMA_CUDA_F16=ON

cmake --build . --config Release -j$(nproc)

# Copy binaries to main directory
echo "[5/6] Organizing binaries..."
cd /content/llama.cpp
cp build/bin/* .

# Step 5: Verify build
echo "[6/6] Verifying installation..."
./llama-cli --version

echo ""
echo "=========================================="
echo "SETUP COMPLETE!"
echo "Binaries: /content/llama.cpp/"
echo "Ready for training!"
echo "=========================================="
