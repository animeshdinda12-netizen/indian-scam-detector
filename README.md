# 🎯 Indian Scam Detector - SmolLM 135M

**Fine-tuned SmolLM-135M for detecting ALL Indian scam messages**

A tiny but powerful model that detects Indian scam messages with percentage confidence scores.

## 🤖 Model Info

- **Base Model**: SmolLM-135M-Instruct (by Hugging Face)
- **Parameters**: 135 Million
- **Size**: ~280MB (Q4_K_M quantization)
- **Training**: LoRA fine-tuning with llama.cpp

## 📊 Scam Categories Detected

| Category | Description |
|----------|-------------|
| **UPI_PAYMENT_FRAUD** | Fake payment notifications, UPI scams |
| **OTP_FRAUD** | OTP phishing, SIM swap scams |
| **LOTTERY_KBC_SCAM** | Fake lottery wins, KBC scams |
| **FAKE_KYC_REQUEST** | Fake KYC/Aadhaar update requests |
| **JOB_PART_TIME_SCAM** | Fake job offers, work-from-home scams |
| **IMPERSONATION_SCAM** | Police, FedEx, IT department impersonation |
| **INVESTMENT_SCAM** | Ponzi schemes, fake investment returns |
| **ROMANCE_SCAM** | Online relationship scams, sweetheart scams |

## 📤 Output Format

```
SCAM (95%) - UPI_PAYMENT_FRAUD

RED FLAGS DETECTED:
- Urgency tactics used
- Suspicious link URL
- Requests immediate action
- Asks to call unknown number

ANALYSIS: Fake payment notification with urgency. Never call unknown numbers for UPI issues.
```

## 🚀 Quick Start

### On Google Colab (Recommended)

1. **Open the notebook**: `Indian_Scam_Detector_Training.ipynb`

2. **Update GitHub credentials** in Step 7:
   ```python
   GITHUB_TOKEN = "ghp_your_token_here"
   GITHUB_REPO = "your-username/indian-scam-detector"
   ```

3. **Run all cells** (Runtime → Run all)

4. **Test the model** in the playground

### Local Setup (After Colab)

```bash
# Download trained model from GitHub
git clone https://github.com/YOUR_USERNAME/indian-scam-detector.git
cd indian-scam-detector/models

# Run inference
cd ../llama.cpp
./llama-cli -m ../models/indian_scam_detector.gguf -p "Your message here"
```

## 📁 Project Structure

```
indian-scam-detector/
├── scripts/
│   ├── 01_setup_colab.sh      # Build llama.cpp with CUDA
│   ├── 02_download_model.sh    # Download SmolLM-135M GGUF
│   ├── 03_prepare_dataset.py  # Create training data
│   ├── 03_train.sh            # Fine-tune model
│   ├── 04_merge.sh            # Merge LoRA with base
│   ├── 05_playground.py       # Test playground
│   └── push_to_github.sh     # Push to GitHub
├── data/
│   ├── scam_train.txt         # Training data
│   └── scam_test.txt          # Test data
├── models/
│   ├── SmolLM-135M.Q4_K_M.gguf       # Base model
│   ├── scam_lora.gguf                 # Trained LoRA
│   └── indian_scam_detector.gguf     # Final model
├── Indian_Scam_Detector_Training.ipynb  # Colab notebook
└── README.md
```

## 🔧 Colab Commands

All scripts are CLI-based. From Colab terminal:

```bash
# Run everything
bash scripts/00_master_runner.sh

# Or step by step
bash scripts/01_setup_colab.sh
bash scripts/02_download_model.sh
python scripts/03_prepare_dataset.py
bash scripts/03_train.sh
bash scripts/04_merge.sh
python scripts/05_playground.py
```

## 📊 Training Specs

| Parameter | Value |
|-----------|-------|
| Model | SmolLM-135M-Instruct |
| LoRA Rank | 8 |
| LoRA Alpha | 16 |
| Context Size | 256 |
| Batch Size | 2 |
| Gradient Acc | 4 |
| Adam Iterations | 1000 |
| Learning Rate | 0.0003 |
| GPU | NVIDIA T4 (Colab Free) |
| Training Time | ~15-30 minutes |

## 📈 Sample Results

### Scam Message
```
Input: "CONGRATULATIONS! You have won Rs.50,00,000 in KBC lottery. Claim now: 9876543210."
Output: SCAM (98%) - LOTTERY_KBC_SCAM
```

### Legitimate Message
```
Input: "Your EMI of Rs.5,500 for Car Loan is due on 15th March."
Output: LEGITIMATE (96%) - Genuine Message
```

## 🎓 Dataset

Training data includes:
- Real Indian scam patterns from public datasets
- Common UPI fraud templates
- OTP phishing examples
- Government impersonation scams
- Investment scheme frauds
- Romance scam templates

## 🔒 Security Notes

- Model returns percentage scores (0-100%)
- Scores 70%+ = Likely scam
- Scores 50-70% = Exercise caution
- Scores below 50% = Likely legitimate

## 📜 License

MIT License - Use freely for any purpose

## 🤝 Contributing

Pull requests welcome! Add more Indian scam patterns to improve accuracy.

---

**Trained with ❤️ using SmolLM 135M + llama.cpp**
