
import pandas as pd
import re
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "dataset" / "raw" / "phishshift_messages.csv"
OUTPUT_FILE = BASE_DIR / "dataset" / "processed" / "cleaned_messages.csv"
AUDIT_FILE = BASE_DIR / "reports" / "duplicate_audit.txt"


def clean_text(text):
    """Normalize message text for analysis."""

    text = str(text).lower()

    # Remove generated variation numbers for duplicate auditing
    text = re.sub(
        r"(simulation|sample) variation number \d+",
        "",
        text
    )

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    # Remove unnecessary punctuation
    text = re.sub(r"[^\w\s]", "", text)

    return text.strip()


def main():

    # Read original dataset
    df = pd.read_csv(INPUT_FILE)

    print("Original dataset loaded:", len(df), "messages")

    # Preserve original data and create cleaned columns
    df["clean_subject"] = df["subject_or_title"].apply(clean_text)
    df["clean_body"] = df["body_text"].apply(clean_text)

    # Combine subject and body for ML training
    df["combined_text"] = (
        df["clean_subject"] + " " + df["clean_body"]
    ).str.strip()

    # Identify repeated normalized messages
    df["duplicate_group_id"] = (
        df.groupby("combined_text").ngroup() + 1
    )

    df["is_duplicate"] = df.duplicated(
        subset=["combined_text"],
        keep="first"
    )

    # Save processed dataset without deleting duplicate rows
    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")

    # Duplicate audit
    total_messages = len(df)
    unique_messages = df["combined_text"].nunique()
    duplicate_rows = int(df["is_duplicate"].sum())

    audit_text = f"""
PHISHSHIFT DUPLICATE AUDIT
==========================

Original messages: {total_messages}
Unique normalized messages: {unique_messages}
Repeated rows after normalization: {duplicate_rows}

Duplicate handling:
- Original raw dataset was preserved.
- Repeated messages were identified.
- No rows were deleted.
- Duplicate groups are recorded in the processed CSV.

Dataset type:
Synthetic educational dataset.

Output file:
{OUTPUT_FILE}
"""

    AUDIT_FILE.write_text(audit_text, encoding="utf-8")

    print("\nPreprocessing completed successfully!")
    print("Processed file:", OUTPUT_FILE)
    print("Duplicate audit:", AUDIT_FILE)
    print("\nTotal messages:", total_messages)
    print("Unique normalized messages:", unique_messages)
    print("Repeated rows:", duplicate_rows)
    print("\nLabel distribution:")
    print(df["label"].value_counts())


if __name__ == "__main__":
    main()
