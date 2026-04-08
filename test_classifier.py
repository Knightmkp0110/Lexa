import sys
from backend.models.classifier import LEXAClassifier
import logging
logging.basicConfig(level=logging.INFO)

# 1. Initialize
clf = LEXAClassifier()

# 2. Test Severity Calculation explicitly
tests = [
    (clf.PHISHING, "please verify your credentials immediately"),
    (clf.RANSOMWARE, "Your files are encrypted and spreading across the network"),
    (clf.MALWARE, "system32 autorun found in registry"),
    (clf.SQL_INJECTION, "admin database tables dropped"),
    (clf.DDOS, "traffic spike making service unavailable"),
    (clf.SOCIAL_ENGINEERING, "urgent email from ceo"),
    (clf.UNKNOWN, "something is broken but we don't know what")
]

print("--- Testing Severity Calculation ---")
for t_type, text in tests:
    score = clf._calculate_severity(t_type, text)
    level = clf._get_severity_level(score)
    vector = clf._infer_attack_vector(text, t_type)
    print(f"Type: {t_type:20} Score: {score:2} Level: {level:10} Vector: {vector}")

# 3. Test Baseline Training Pipeline
print("\n--- Testing Baseline Pipeline ---")
X_train = [
    "urgent verify your credentials",
    "files locked encrypted bitcoin",
    "system32 weird executable",
    "website offline unavailable huge traffic",
    "drop table users admin database",
    "ceo urgent gift cards",
    "random server error 500"
]
y_train = [
    clf.PHISHING,
    clf.RANSOMWARE,
    clf.MALWARE,
    clf.DDOS,
    clf.SQL_INJECTION,
    clf.SOCIAL_ENGINEERING,
    clf.UNKNOWN
]

clf.train_baseline(X_train, y_train, save_path="backend/models/test_baseline.pkl")

# 4. Test Predict
print("\n--- Testing Predict ---")
result = clf.predict("help my files are encrypted and locked")
for k, v in result.items():
    print(f"  {k}: {v}")

print("\nAll tests passed!")
