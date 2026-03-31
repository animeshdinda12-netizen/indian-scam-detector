#!/usr/bin/env python3
"""
============================================
Indian Scam Detector - Dataset Preparation
============================================
Creates comprehensive training data with ALL Indian scam categories:
1. UPI/Payment Fraud
2. OTP Scams
3. Lottery/KBC Scams
4. Fake KYC Requests
5. Job/Part-time Scams
6. Impersonation Scams (FedEx, Police, etc.)
7. Investment Scams
8. Romance Scams
"""

import os
import random

# All Indian scam categories with real examples
SCAM_CATEGORIES = {
    "UPI_PAYMENT_FRAUD": [
        "Your bank account has been debited Rs.50,000. If not you, call immediately 9876543210 to reverse.",
        "URGENT: Your UPI account will be suspended. Update KYC now at example.com/upi-kyp",
        "Rs.25,000 credited to your account from NPCI. To reverse call 9876543210.",
        "Your Paytm account is locked. Verify your identity at paytm-secure.com to avoid permanent suspension.",
        "Dear Customer, ₹10,000 has been deducted from your account for Amazon Prime. To cancel call 9876543210.",
        "ALERT: Suspicious transaction of ₹45,000 from your HDFC account. If not recognized, click here: bit.ly/hdfc-secure",
        "Your Google Pay account needs verification. Complete within 24 hours or lose access. example.com/gpay-verify",
        "URGENT: Your bank account is compromised. Transfer all money to safety account 9876543210 immediately.",
        "₹5000 cashback credited to your account. To claim reward click: example.com/cashback-claim",
        "Your Aadhaar is linked to fraudulent UPI transactions. Call 9876543210 to verify.",
    ],
    "OTP_FRAUD": [
        "Your OTP for SBI transaction is 123456. Do not share with anyone. Bank never asks for OTP.",
        "Alert! Your debit card ending 1234 has been used for ₹20,000 at Amazon. OTP 654321 to cancel.",
        "We have received your KYC update request. OTP 789012 to confirm. Do not share.",
        "Dear Customer, your Aadhaar verification OTP is 456789. Do not share with anyone.",
        "Your Netflix subscription renewal OTP is 321654. If not you, call immediately.",
        "ALERT: Someone tried to change your profile. OTP 654123 to deny access.",
        "Your credit card limit increase OTP is 987654. Do not share.",
        "IRS refund processing OTP: 147258. Valid for 5 minutes only.",
        "Your bank password change OTP is 258369. Do not share with callers.",
        "Dear Customer, your SIM swap request OTP is 369852. Do not authorize.",
    ],
    "LOTTERY_KBC_SCAM": [
        "CONGRATULATIONS! You have won Rs.50,00,000 in KBC (Kaun Banega Crorepati) lottery. Claim now: 9876543210.",
        "Dear Winner, your mobile number has won Rs.25,00,000 in National Lottery. Contact: agent@lottery.com",
        "Congratulations! You have won 1 crore rupees in Amazon Lucky Draw. Processing fee Rs.5000 to receive prize.",
        "KBC Official: You have won Rs.75,00,000. Send documents and Rs.10,000 processing fee to claim.",
        "Dear Customer, you have been selected for Rs.1 crore lottery from Indian Railway. Claim: 9876543210.",
        "ALERT: Your number won Rs.5 crore in Dubai International Lottery. Contact: claim@lottodubai.com",
        "Congratulations! You won Rs.50 lakh in PM Relief Fund lottery. Send ID proof and Rs.5000 to receive.",
        "Dear Lucky Winner, You have won Rs.2 crore in HDFC Bank Lucky Draw. Processing fee: Rs.15,000.",
        "KBC LOTTERY WINNER: Your mobile 9876543210 has won Rs.1 crore. Call 9876543210 to claim.",
        "You have won Rs.10 lakh in Government of India Subsidy scheme. Claim now by calling 9876543210.",
    ],
    "FAKE_KYC_REQUEST": [
        "Your Aadhaar KYC has expired. Update within 24 hours at example.com/aadhaar-kyc or account will be frozen.",
        "Dear Customer, your PAN card KYC is pending. Update now at example.com/pan-kyc to avoid penalties.",
        "RBI Compliance: Your bank account KYC is incomplete. Update immediately at example.com/rbi-kyc or account will be frozen.",
        "URGENT: Your Jan Dhan account KYC update required. Click here: example.com/jandhan-verify",
        "Your DigiLocker KYC has failed verification. Re-verify at example.com/digilocker-kyc within 48 hours.",
        "KYC Update Alert: Your SIM card requires verification. Update at example.com/sim-kyc to avoid deactivation.",
        "Government directive: All citizens must complete DBT KYC. Update at example.com/dbt-verify immediately.",
        "Your GST registration KYC is due. Complete verification at example.com/gst-kyc to avoid cancellation.",
        "Dear Customer, your PENSION KYC needs immediate verification. Visit example.com/pension-kyc or lose benefits.",
        "ALERT: Your ration card KYC verification failed. Update at example.com/ration-verify within 7 days.",
    ],
    "JOB_PART_TIME_SCAM": [
        "Part-time job opportunity: Earn Rs.5000 daily by just liking YouTube videos. WhatsApp: 9876543210",
        "Work from home: We need 50 people to assemble pens at home. Rs.200 per pen. Send Rs.1000 registration fee.",
        "Amazon Flex Job: Earn Rs.800 daily delivering packages. Register now at example.com/amazon-flex",
        "Data entry job: Type 500 pages monthly from home. Salary Rs.25,000. Send documents to hr@jobs-zone.com",
        "Dear Candidate, you are shortlisted for IT job. Join by paying registration fee Rs.5000. Contact: 9876543210.",
        "Online typing job: Rs.50 per page. Earn Rs.15,000 monthly. Register: example.com/typing-jobs",
        "Home based assembly work: Make greeting cards and earn Rs.500 daily. Investment Rs.3000 required.",
        "You have been selected for government job. Join after document verification. Pay processing fee Rs.10,000.",
        "Free fire gaming job: Play games and earn Rs.1000 daily. Download app and start earning: example.com/game-earn",
        "Instagram follower job: Get paid Rs.20 per follow. Earn Rs.5000 weekly. Join: example.com/social-work",
    ],
    "IMPERSONATION_SCAM": [
        "FedEx Delivery: Your package is stuck at customs. Pay Rs.2000 clearance fee: example.com/fedex-clearance",
        "Mumbai Police: FIR registered on your Aadhaar. To avoid arrest call advocate 9876543210.",
        "Customs Department: Illegal items found in your parcel. Pay fine Rs.50,000 or face legal action. 9876543210",
        "Income Tax Department: Undisclosed income of Rs.10 lakh found. Pay penalty at example.com/it-verify to avoid prosecution.",
        "FedEx: Your parcel contains illegal products. Pay clearance fee Rs.5000 at example.com/customs-pay",
        "Delhi Police: Your mobile number used in fraud case. Contact Cyber Crime Cell: 9876543210 immediately.",
        "BSNL Customer: Your SIM will be disconnected in 24 hours. Press 1 to extend or call 9876543210.",
        "CBI Investigation: Your account involved in money laundering. Send Rs.25,000 to secure account. 9876543210",
        "Indian Post: Customs duty pending for your international package. Pay Rs.1500 at example.com/post-customs",
        "WhatsApp Official: Your account will be deleted in 24 hours. Verify at example.com/whatsapp-verify",
    ],
    "INVESTMENT_SCAM": [
        "Double your money in 90 days! Invest in our guaranteed return scheme. Rs.10,000 becomes Rs.20,000.",
        "Crypto investment: Buy Bitcoin at 50% discount. Limited offer. Invest at example.com/crypto-offer",
        "Stock tips: Get insider trading tips for 300% returns. Premium subscription: Rs.50,000 monthly.",
        "Pyramid scheme: Join now and earn Rs.100 daily for each referral. Initial investment Rs.5000.",
        "MLM Business: Earn lakhs monthly by selling health products. Join now with Rs.10,000 kit.",
        "Fixed deposit scheme: Get 24% interest per annum. Limited time offer from XYZ Finance. Invest Rs.50,000.",
        "Pension scheme: Double your retirement fund in 5 years. Government backed. Contact: 9876543210.",
        "Share market advisory: Premium tips for Nifty 50 stocks. 1 month subscription Rs.25,000.",
        "Gold investment: Buy digital gold at 30% discount. Sell anytime. example.com/gold-buy",
        "FD alternative: Returns up to 15% p.a. Safe and secure. Minimum investment Rs.25,000. example.com/fd-scheme",
    ],
    "ROMANCE_SCAM": [
        "Hi dear, I am American soldier on UN peace mission. Need help to send emergency package to India. Will repay.",
        "I am British doctor working in Nigeria. Cannot access bank. Please send Rs.50,000 for surgery. I will marry you.",
        "Beautiful Russian girl wants Indian husband. Send money for visa processing. We meet soon. Love you.",
        "I am widow from Dubai. Want to invest 10 crore in India. Need trusted partner. Send bank details.",
        "Army officer: Fallen in love with your profile. Need money to take leave. Will marry after mission. 9876543210",
        "I am NRI from USA. Coming to India to marry you. Send Rs.30,000 for flight ticket. Love you honey.",
        "Beautiful Nigerian princess. Need help transferring inheritance of 50 million USD. Your commission 10%.",
        "I am surgeon in UN. Need money for equipment. You are only one I trust. Send via Western Union.",
        "Online boyfriend/girlfriend from social media: Need emergency loan Rs.20,000. Will repay with interest.",
        "Sugar Daddy offer: Get Rs.50,000 monthly allowance. Interested? Send WhatsApp to connect. 9876543210",
    ],
}

# Legitimate messages for contrast
LEGITIMATE_MESSAGES = [
    "Your account balance is Rs.10,250. Mini statement: Cr Dr Amount Balance. Available balance: Rs.10,250.",
    "Your EMI of Rs.5,500 for Car Loan is due on 15th March. Auto-debit enabled from A/C ending 5678.",
    "Thank you for your payment of Rs.2,500. Transaction ID: TXN123456. Receipt sent to registered email.",
    "Your train ticket TKT123456 confirmed. Train 12578 from Mumbai to Delhi. Departure: 10:30 AM.",
    "Dear Customer, your DTH recharge of Rs.599 successful. Balance valid till 28th March 2025.",
    "Your salary of Rs.45,000 credited to A/C ending 1234. UTR: UTRN123456789. Available balance: Rs.52,340.",
    "Gas booking confirmed. Next delivery: 25th March. Cashback of Rs.50 credited to your account.",
    "Your mobile number linked to Aadhaar successfully. UIDAI confirmation received.",
    "OTP for Login: 654321. Valid for 5 minutes. Do not share with anyone.",
    "Your insurance premium of Rs.12,000 received. Policy renewal date: 1st April 2025.",
    "Order placed on Amazon. Rs.1,299 will be deducted. Delivery by 28th March. Track at amazon.in/track.",
    "Your electricity bill of Rs.1,850 due on 10th March. Pay online or avoid disconnection.",
    "Congratulations! Your PPF contribution of Rs.5,000 successful. Balance: Rs.2,50,000.",
    "Mutual fund SIP of Rs.5,000 executed successfully. Units allocated: 125. NAV: Rs.40.25.",
    "Your complaint #COMP12345 registered. Expected resolution: 7 working days.",
]


def generate_training_samples():
    """Generate comprehensive training samples"""
    samples = []

    # Generate scam samples for each category
    for category, messages in SCAM_CATEGORIES.items():
        for message in messages:
            scam_score = random.randint(85, 99)
            red_flags = get_red_flags(category)

            sample = f"""<|im_start|>user
SCAM DETECTOR: Analyze this Indian message. Return SCAM percentage, category, and red flags.
Message: "{message}"
<|im_end|>
<|im_start|>assistant
SCAM ({scam_score}%) - {category.replace("_", " ")}

RED FLAGS DETECTED:
{red_flags}

ANALYSIS: {get_analysis(message, category)}
"""
            samples.append(sample)

    # Generate legitimate message samples
    for message in LEGITIMATE_MESSAGES:
        legit_score = random.randint(1, 12)

        sample = f"""<|im_start|>user
SCAM DETECTOR: Analyze this Indian message. Return SCAM percentage, category, and red flags.
Message: "{message}"
<|im_end|>
<|im_start|>assistant
LEGITIMATE ({100 - legit_score}%) - Genuine Message

ANALYSIS: This appears to be a legitimate message from a trusted source. No suspicious elements detected.
"""
        samples.append(sample)

    # Generate ambiguous cases (moderate scores)
    for _ in range(20):
        # Mix of borderline cases
        borderline = random.choice(
            [
                "Your offer is good but needs verification. Call back at official number.",
                "Update your contact details. Click here: example.com/update",
                "Congratulations winner. But we need to verify your identity first.",
                "Your bonus will be credited after completing profile update.",
                "Prize claim requires small processing fee. Refundable deposit.",
            ]
        )
        score = random.randint(30, 70)

        sample = f"""<|im_start|>user
SCAM DETECTOR: Analyze this Indian message. Return SCAM percentage, category, and red flags.
Message: "{borderline}"
<|im_end|>
<|im_start|>assistant
{"SCAM" if score > 50 else "BORDERLINE" if score > 40 else "LEGITIMATE"} ({score}%) - {"Suspicious Pattern" if score > 50 else "Exercise Caution" if score > 40 else "Mostly Safe"}

ANALYSIS: This message requires verification. When in doubt, verify through official channels.
"""
        samples.append(sample)

    random.shuffle(samples)
    return samples


def get_red_flags(category):
    """Get red flags for each category"""
    red_flags_map = {
        "UPI_PAYMENT_FRAUD": "- Urgency tactics used\n- Suspicious link URL\n- Requests immediate action\n- Asks to call unknown number",
        "OTP_FRAAD": "- OTP request from unknown source\n- Threat of account closure\n- Pressure to act immediately\n- Asks for sensitive data",
        "LOTTERY_KBC_SCAM": "- Unexpected lottery win\n- Request for processing fee\n- Prize too good to be true\n- No recall of participation",
        "FAKE_KYC_REQUEST": "- Fake urgency\n- Suspicious link\n- Threat of account freeze\n- Unofficial source",
        "JOB_PART_TIME_SCAM": "- Guaranteed income claims\n- Registration fee required\n- No company verification\n- Work from home promise too good",
        "IMPERSONATION_SCAM": "- Threat of legal action\n- Authority impersonation\n- Emergency pressure\n- Call unknown number",
        "INVESTMENT_SCAM": "- Guaranteed returns promise\n- High returns claim\n- Pressure to invest quickly\n- Unregistered scheme",
        "ROMANCE_SCAM": "- Online relationship promise\n- Money request for emergency\n- Foreign national unknown to user\n- Inconsistent stories",
    }
    return red_flags_map.get(category, "- Multiple red flags detected")


def get_analysis(message, category):
    """Generate analysis text"""
    analyses = {
        "UPI_PAYMENT_FRAUD": "Fake payment notification with urgency. Never call unknown numbers for UPI issues.",
        "OTP_FRAUD": "Social engineering attempt. Banks never ask for OTP over SMS.",
        "LOTTERY_KBC_SCAM": "Classic lottery fraud. You cannot win a lottery you never entered.",
        "FAKE_KYC_REQUEST": "Phishing attempt. KYC updates never require immediate payment.",
        "JOB_PART_TIME_SCAM": "Job scam targeting unemployed. Legitimate jobs don't require upfront payment.",
        "IMPERSONATION_SCAM": "Authority impersonation fraud. Police/government never demand money via phone.",
        "INVESTMENT_SCAM": "Pyramid/scam investment scheme. Guaranteed returns are always scams.",
        "ROMANCE_SCAM": "Romance scam targeting emotional vulnerability. Never send money to online acquaintances.",
    }
    return analyses.get(category, "Suspicious message requiring verification.")


def save_datasets():
    """Save training and test datasets"""
    print("Generating training samples...")
    samples = generate_training_samples()

    # Split into train/test
    split_idx = int(len(samples) * 0.85)
    train_samples = samples[:split_idx]
    test_samples = samples[split_idx:]

    # Save training data
    train_path = "/content/indian-scam-detector/data/scam_train.txt"
    os.makedirs(os.path.dirname(train_path), exist_ok=True)

    with open(train_path, "w", encoding="utf-8") as f:
        f.write("\n\n".join(train_samples))

    # Save test data
    test_path = "/content/indian-scam-detector/data/scam_test.txt"
    with open(test_path, "w", encoding="utf-8") as f:
        f.write("\n\n".join(test_samples))

    print(f"Dataset creation complete!")
    print(f"Training samples: {len(train_samples)}")
    print(f"Test samples: {len(test_samples)}")
    print(f"Categories covered: {len(SCAM_CATEGORIES)}")
    print(f"\nScam categories:")
    for cat in SCAM_CATEGORIES.keys():
        print(f"  - {cat}")


if __name__ == "__main__":
    save_datasets()
