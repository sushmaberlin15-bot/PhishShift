
import pandas as pd
from pathlib import Path
from datetime import date, timedelta

# Project root folder
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_FILE = BASE_DIR / "dataset" / "raw" / "phishshift_messages.csv"

phishing_templates = [
    ("Account verification required",
     "A simulated security notice asks the recipient to review an unexpected account verification request."),
    ("Unusual sign-in activity",
     "A simulated alert reports an unfamiliar sign-in and urges the recipient to review account activity."),
    ("Mailbox storage warning",
     "A simulated email claims mailbox storage is nearly full and requests an account review."),
    ("Delivery notification",
     "A simulated delivery message claims a parcel is waiting and asks the recipient to review delivery details."),
    ("Payment confirmation issue",
     "A simulated payment notice claims a transaction needs confirmation through an account review."),
    ("Document sharing alert",
     "A simulated message claims a document was shared and requests an unexpected sign-in."),
    ("Subscription expiry notice",
     "A simulated notice claims a subscription will expire and requests immediate account action."),
    ("Security update request",
     "A simulated message asks the recipient to complete an unexpected security update."),
    ("Reward notification",
     "A simulated message claims the recipient has an unclaimed reward and requests personal account verification."),
    ("Invoice review request",
     "A simulated invoice notification asks the recipient to open an unexpected attachment or review a payment.")
]

legitimate_templates = [
    ("Class timetable update",
     "The department has published an updated class timetable. Please check the college notice board for details."),
    ("Library due date reminder",
     "This is a reminder that your borrowed library book is due soon. Please return or renew it at the library."),
    ("Meeting schedule",
     "The project meeting is scheduled for the announced time. Please bring your progress notes."),
    ("Exam timetable published",
     "The examination timetable is available through the official college portal."),
    ("Assignment submission reminder",
     "Please submit your assignment through the usual college submission process before the announced deadline."),
    ("Attendance update",
     "Your attendance summary has been updated in the student portal. Contact your department if you notice an error."),
    ("Fee receipt notification",
     "Your recent fee payment receipt is available in the official student portal."),
    ("Workshop announcement",
     "The department is organizing a technical workshop. Interested students can register through the college office."),
    ("Holiday announcement",
     "The college has published an update about the upcoming holiday. Please refer to the official notice."),
    ("Course material available",
     "The faculty has uploaded new course materials to the usual learning platform.")
]

rows = []
message_number = 1
start_date = date(2026, 1, 1)

# Generate 250 phishing messages
for campaign_index, (subject, body) in enumerate(phishing_templates, start=1):
    for variation in range(25):
        rows.append({
            "message_id": f"MSG{message_number:04d}",
            "channel": "Email" if variation % 2 == 0 else "SMS",
            "subject_or_title": subject,
            "body_text": body + f" Simulation variation number {variation + 1}.",
            "sanitized_url_features": "No live URL; simulated suspicious link reference",
            "sender_domain_type": "Unverified external sender",
            "label": "Phishing",
            "campaign_group": f"PHISH_CAMPAIGN_{campaign_index:02d}",
            "collected_date": (start_date + timedelta(days=variation)).isoformat()
        })
        message_number += 1

# Generate 250 legitimate messages
for campaign_index, (subject, body) in enumerate(legitimate_templates, start=1):
    for variation in range(25):
        rows.append({
            "message_id": f"MSG{message_number:04d}",
            "channel": "Email" if variation % 2 == 0 else "SMS",
            "subject_or_title": subject,
            "body_text": body + f" Sample variation number {variation + 1}.",
            "sanitized_url_features": "No URL included",
            "sender_domain_type": "Known institutional sender (simulated)",
            "label": "Legitimate",
            "campaign_group": f"LEGIT_CAMPAIGN_{campaign_index:02d}",
            "collected_date": (start_date + timedelta(days=variation)).isoformat()
        })
        message_number += 1

# Save dataset
df = pd.DataFrame(rows)
df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")

print("Dataset created successfully!")
print("File:", OUTPUT_FILE)
print("Total messages:", len(df))
print("\nLabel distribution:")
print(df["label"].value_counts())
print("\nChannel distribution:")
print(df["channel"].value_counts())
print("\nCampaign groups:", df["campaign_group"].nunique())
print("\nFirst 5 records:")
print(df.head().to_string(index=False))
