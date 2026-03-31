# 🚀 QUICK START GUIDE

## Indian Scam Detector - SmolLM 135M

### What Was Created

All scripts are ready in this repository. Training happens on Google Colab (NOT on your local system).

---

## 📋 Step-by-Step Instructions

### Step 1: Create GitHub Repository

1. Go to: https://github.com/new
2. Repository name: `indian-scam-detector`
3. Make it **Public**
4. Click "Create repository"

### Step 2: Get GitHub Token

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Name: `colab-token`
4. Scopes: ✅ `repo` (Full control)
5. Generate and **COPY THE TOKEN**

### Step 3: Open Colab

1. Go to: https://colab.research.google.com
2. Upload this file: `Indian_Scam_Detector_Training.ipynb`

### Step 4: Update Credentials

In the notebook, update Step 7 with your credentials:

```python
GITHUB_TOKEN = "ghp_your_token_here"  # Paste your token
GITHUB_REPO = "your-username/indian-scam-detector"
```

### Step 5: Run Everything

**Option A: Run All at Once**
```
Runtime → Run all
```

**Option B: Run Step by Step**
- Cell 1: Clone repo
- Cell 2: Setup (5-10 min)
- Cell 3: Download model (2-3 min)
- Cell 4: Prepare data (instant)
- Cell 5: Train (15-30 min)
- Cell 6: Merge (1 min)
- Cell 7: Test playground

### Step 6: Get Your Model

After training completes:
1. Model will be in: `/content/indian-scam-detector/models/`
2. Download: `indian_scam_detector.gguf`
3. Use with llama.cpp

---

## 🎮 Testing Your Model

In Colab, run:
```bash
cd /content/indian-scam-detector
python scripts/05_playground.py
```

Example test:
```
Message: "You won 1 crore in KBC lottery!"
Expected: SCAM (98%) - LOTTERY_KBC_SCAM
```

---

## 📱 Usage After Training

### Run Locally with llama.cpp

```bash
# Download model from GitHub releases
wget https://github.com/YOUR_USER/indian-scam-detector/releases/download/v1/indian_scam_detector.gguf

# Run inference
./llama-cli -m indian_scam_detector.gguf -p "Your message here"
```

### Run in Ollama

```bash
# Convert to Ollama format
# (instructions in wiki)

# Run
ollama run scam-detector "Your scam message"
```

---

## 🔧 Troubleshooting

### "CUDA not found" error
```bash
# In Colab, run:
!nvidia-smi
!nvcc --version
```

### "Model download failed"
```bash
# Manually download:
!wget https://huggingface.co/QuantFactory/SmolLM-135M-Instruct-GGUF/resolve/main/SmolLM-135M.Q4_K_M.gguf
```

### "Training too slow"
- Normal for T4 GPU
- Expected: 15-30 minutes
- Use smaller `--adam-iter` for faster training

---

## 📊 Expected Results

| Message Type | Expected Output |
|-------------|----------------|
| Lottery scam | SCAM (95%+) |
| Fake KYC | SCAM (90%+) |
| UPI fraud | SCAM (88%+) |
| Legitimate bank SMS | LEGITIMATE (90%+) |

---

## 🎯 Model Accuracy

With ~500 training samples covering all categories:
- High accuracy for known scam patterns
- May need more data for edge cases
- Fine-tune further for production use

---

**Questions?** Open an issue on GitHub!

---

Happy Scam Detecting! 🎯
