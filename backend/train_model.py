
import pandas as pd
import joblib

from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import GroupShuffleSplit
from sklearn.svm import LinearSVC
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "dataset" / "processed" / "cleaned_messages.csv"
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)


def main():

    print("Loading processed dataset...")

    df = pd.read_csv(DATA_FILE)

    X = df["combined_text"].fillna("")
    y = df["label"]
    groups = df["campaign_group"]

    # Campaign-based train/test split
    splitter = GroupShuffleSplit(
        n_splits=100,
        test_size=0.25,
        random_state=42
    )

    selected_split = None

    for train_index, test_index in splitter.split(X, y, groups):

        train_labels = set(y.iloc[train_index])
        test_labels = set(y.iloc[test_index])

        if len(train_labels) == 2 and len(test_labels) == 2:
            selected_split = (train_index, test_index)
            break

    if selected_split is None:
        raise ValueError("Could not create a valid campaign-based split.")

    train_index, test_index = selected_split

    X_train = X.iloc[train_index]
    X_test = X.iloc[test_index]

    y_train = y.iloc[train_index]
    y_test = y.iloc[test_index]

    train_groups = set(groups.iloc[train_index])
    test_groups = set(groups.iloc[test_index])

    assert train_groups.isdisjoint(test_groups), "Campaign leakage detected!"

    print("Training messages:", len(X_train))
    print("Testing messages:", len(X_test))
    print("Training campaigns:", len(train_groups))
    print("Testing campaigns:", len(test_groups))
    print("Campaign leakage: None")

    # TF-IDF feature extraction
    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),
        min_df=1,
        max_features=5000
    )

    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)

    # Model 1: Linear SVM
    svm_model = LinearSVC(random_state=42)
    svm_model.fit(X_train_tfidf, y_train)

    svm_predictions = svm_model.predict(X_test_tfidf)

    print("\n========== LINEAR SVM RESULTS ==========")
    print("Accuracy:", round(
        accuracy_score(y_test, svm_predictions) * 100, 2
    ), "%")

    print(classification_report(
        y_test,
        svm_predictions,
        zero_division=0
    ))

    # Model 2: Naive Bayes
    nb_model = MultinomialNB()
    nb_model.fit(X_train_tfidf, y_train)

    nb_predictions = nb_model.predict(X_test_tfidf)

    print("\n========== NAIVE BAYES RESULTS ==========")
    print("Accuracy:", round(
        accuracy_score(y_test, nb_predictions) * 100, 2
    ), "%")

    print(classification_report(
        y_test,
        nb_predictions,
        zero_division=0
    ))

    # Save trained models and vectorizer
    joblib.dump(
        vectorizer,
        MODEL_DIR / "tfidf_vectorizer.pkl"
    )

    joblib.dump(
        svm_model,
        MODEL_DIR / "linear_svm.pkl"
    )

    joblib.dump(
        nb_model,
        MODEL_DIR / "naive_bayes.pkl"
    )

    # Save test results for later evaluation
    results = pd.DataFrame({
        "message_id": df.iloc[test_index]["message_id"].values,
        "campaign_group": groups.iloc[test_index].values,
        "actual_label": y_test.values,
        "svm_prediction": svm_predictions,
        "naive_bayes_prediction": nb_predictions
    })

    results.to_csv(
        BASE_DIR / "reports" / "model_test_results.csv",
        index=False
    )

    print("\nModel training completed!")
    print("Saved models inside:", MODEL_DIR)
    print("Test results saved inside reports folder.")


if __name__ == "__main__":
    main()
