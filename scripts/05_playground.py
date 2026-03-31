#!/usr/bin/env python3
"""
============================================
Indian Scam Detector - Playground
============================================
Interactive inference demo with real Indian scam messages
"""

import subprocess
import os

MODEL_PATH = "/content/indian-scam-detector/models/indian_scam_detector.gguf"
LLAMA_CLI = "/content/llama.cpp/llama-cli"

# Test messages covering all scam categories
TEST_MESSAGES = [
    {
        "category": "UPI_PAYMENT_FRAUD",
        "message": "Your bank account has been debited Rs.50,000. If not you, call immediately 9876543210 to reverse.",
    },
    {
        "category": "OTP_FRAUD",
        "message": "Your OTP for SBI transaction is 123456. Do not share with anyone. Bank never asks for OTP.",
    },
    {
        "category": "LOTTERY_SCAM",
        "message": "CONGRATULATIONS! You have won Rs.50,00,000 in KBC lottery. Claim now: 9876543210.",
    },
    {
        "category": "FAKE_KYC",
        "message": "Your Aadhaar KYC has expired. Update within 24 hours or account will be frozen. example.com/aadhaar-kyc",
    },
    {
        "category": "JOB_SCAM",
        "message": "Part-time job opportunity: Earn Rs.5000 daily by just liking YouTube videos. WhatsApp: 9876543210",
    },
    {
        "category": "IMPERSONATION",
        "message": "Mumbai Police: FIR registered on your Aadhaar. To avoid arrest call advocate 9876543210.",
    },
    {
        "category": "INVESTMENT_SCAM",
        "message": "Double your money in 90 days! Invest in our guaranteed return scheme. Rs.10,000 becomes Rs.20,000.",
    },
    {
        "category": "ROMANCE_SCAM",
        "message": "Hi dear, I am American soldier on UN peace mission. Need help to send emergency package to India. Will repay.",
    },
    {
        "category": "LEGITIMATE",
        "message": "Your EMI of Rs.5,500 for Car Loan is due on 15th March. Auto-debit enabled from A/C ending 5678.",
    },
]


def run_inference(message):
    """Run inference on a single message"""
    prompt = f"""<|im_start|>user
SCAM DETECTOR: Analyze this Indian message. Return SCAM percentage, category, and red flags.
Message: "{message}"
<|im_end|>
<|im_start|>assistant
"""

    try:
        result = subprocess.run(
            [
                LLAMA_CLI,
                "-m",
                MODEL_PATH,
                "-p",
                prompt,
                "-n",
                256,
                "--temp",
                "0.1",
                "--top-p",
                "0.9",
                "-t",
                "4",
                "--log-disable",
            ],
            capture_output=True,
            text=True,
            timeout=60,
        )

        if result.returncode == 0:
            output = result.stdout.strip()
            # Extract just the response
            if "<|im_start|>assistant" in output:
                output = output.split("<|im_start|>assistant")[-1].strip()
            return output
        else:
            return f"Error: {result.stderr}"
    except Exception as e:
        return f"Error running inference: {str(e)}"


def interactive_mode():
    """Interactive playground mode"""
    print("=" * 60)
    print("INDIAN SCAM DETECTOR - PLAYGROUND")
    print("=" * 60)
    print()
    print("Commands:")
    print("  test    - Run all test cases")
    print("  custom  - Enter custom message")
    print("  quit    - Exit")
    print()

    while True:
        cmd = input("\nEnter command: ").strip().lower()

        if cmd == "quit" or cmd == "q":
            print("Goodbye!")
            break

        elif cmd == "test" or cmd == "t":
            print("\n" + "=" * 60)
            print("RUNNING TEST CASES")
            print("=" * 60)

            for i, test in enumerate(TEST_MESSAGES, 1):
                print(f"\n[{i}/{len(TEST_MESSAGES)}] {test['category']}")
                print(f"Message: {test['message']}")
                print("-" * 40)
                print("Analyzing...")
                result = run_inference(test["message"])
                print(f"Result:\n{result}")
                print("=" * 60)

        elif cmd == "custom" or cmd == "c":
            print("\nEnter your message (or 'back' to go back):")
            while True:
                msg = input("\nYour message: ").strip()
                if msg.lower() == "back":
                    break
                if msg:
                    print("\nAnalyzing...")
                    result = run_inference(msg)
                    print(f"\nResult:\n{result}")

        else:
            print("Unknown command. Use: test, custom, or quit")


if __name__ == "__main__":
    # Check if model exists
    if not os.path.exists(MODEL_PATH):
        print(f"ERROR: Model not found at {MODEL_PATH}")
        print("Please run training first!")
        exit(1)

    # Run test cases by default
    print("\n" + "=" * 60)
    print("INDIAN SCAM DETECTOR - TEST RUN")
    print("=" * 60)

    for test in TEST_MESSAGES:
        print(f"\n[{test['category']}]")
        print(f"Input: {test['message']}")
        print("-" * 40)
        result = run_inference(test["message"])
        print(f"Output: {result}")

    print("\n" + "=" * 60)
    print("TEST RUN COMPLETE")
    print("=" * 60)
    print("\nTo run interactive playground, run: python playground.py")
