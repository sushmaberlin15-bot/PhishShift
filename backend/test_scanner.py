
from scanner import scan_message

test_messages = [
    "URGENT: Verify your account immediately due to unusual sign in activity.",
    "Your college timetable has been updated. Please check the student portal.",
    "Your account needs an unexpected security verification."
]

for number, message in enumerate(test_messages, start=1):

    print("\nTEST", number)
    print("Message:", message)

    result = scan_message(message)

    print("Status:", result["status"])
    print("Prediction:", result["prediction"])
    print("Risk:", result["risk"])
    print("Rules detected:", result["rules_detected"])
