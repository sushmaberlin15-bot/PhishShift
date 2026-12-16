
import pandas as pd
from pathlib import Path
from sklearn.metrics import confusion_matrix, classification_report

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "reports" / "model_test_results.csv"
OUTPUT_FILE = BASE_DIR / "reports" / "evaluation_report.txt"


def evaluate_model(actual, predicted, model_name):

    labels = ["Legitimate", "Phishing"]

    matrix = confusion_matrix(
        actual,
        predicted,
        labels=labels
    )

    tn, fp, fn, tp = matrix.ravel()

    report = classification_report(
        actual,
        predicted,
        labels=labels,
        zero_division=0
    )

    result = f"""
========================================
{model_name} EVALUATION
========================================

Confusion Matrix:
                    Predicted
                 Legitimate  Phishing
Actual Legitimate    {tn}       {fp}
Actual Phishing      {fn}       {tp}

True Negatives: {tn}
False Positives: {fp}
False Negatives: {fn}
True Positives: {tp}

Classification Report:
{report}
"""

    return result


def main():

    df = pd.read_csv(INPUT_FILE)

    actual = df["actual_label"]

    svm_result = evaluate_model(
        actual,
        df["svm_prediction"],
        "LINEAR SVM"
    )

    nb_result = evaluate_model(
        actual,
        df["naive_bayes_prediction"],
        "NAIVE BAYES"
    )

    full_report = (
        "PHISHSHIFT MODEL EVALUATION REPORT\n"
        + svm_result
        + nb_result
        + "\nDataset: Synthetic educational dataset\n"
        + "Test messages: "
        + str(len(df))
    )

    OUTPUT_FILE.write_text(
        full_report,
        encoding="utf-8"
    )

    print(full_report)

    print("\nEvaluation report saved successfully!")
    print("File:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
