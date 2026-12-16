
from scanner import scan_message

test_cases = [
    "URGENT! Verify your account immediately!",
    "verify-your-account now",
    "CLAIM YOUR REWARD!!!",
    "Your college timetable has been updated.",
    "Your password reset request was received.",
    "ACCOUNT SUSPENDED!!! Verify now.",
    "Unusual sign in detected on your account.",
    "Congratulations!!! Claim your reward now..."
]

print("=" * 55)
print("PHISHSHIFT ROBUSTNESS TESTING")
print("=" * 55)

for i, message in enumerate(test_cases, start=1):

    result = scan_message(message)

    print(f"\nTest Case {i}")
    print("Message:", message)
    print("Status:", result["status"])
    print("Model:", result.get("model_label"))
    print("Risk:", result["risk"])
    print("Rules:", result["rules_detected"])

print("\nRobustness testing completed.")
