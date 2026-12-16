# PhishShift – Machine Learning Based Phishing Message Risk Scanner

## Project Overview

PhishShift is a Machine Learning-based web application designed to identify potentially suspicious phishing messages. It analyzes message content using Machine Learning models and rule-based detection techniques to estimate the risk level of a message.

The system classifies messages into three categories: **Phishing, Legitimate, and Manual Review**. It also provides a dashboard to view scan statistics, detected reasons, analytics, and previous scan history.

## Features

- **Message Scanning:** Analyze email and SMS message content.
- **Machine Learning Detection:** Uses Linear Support Vector Machine (SVM) and Naive Bayes models.
- **Rule-Based Detection:** Identifies suspicious phrases and URL indicators.
- **Risk Classification:** Displays Phishing, Legitimate, or Manual Review results.
- **Dashboard:** Displays total scans and message classification statistics.
- **Scan History:** Stores and displays previously scanned messages.
- **Analytics:** Visualizes message risk distribution.
- **SQLite Database:** Stores scan records and related results.
- **Responsive Interface:** Dark-themed dashboard built with HTML, CSS, and JavaScript.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | HTML, CSS, JavaScript |
| Backend | FastAPI |
| Machine Learning | Scikit-learn |
| ML Algorithms | Linear SVM, Naive Bayes |
| Text Processing | TF-IDF Vectorization |
| Database | SQLite |
| Server | Uvicorn |
| Version Control | Git and GitHub |

## Project Structure

```text
PhishShift/
│
├── backend/
│   ├── main.py
│   ├── scanner.py
│   ├── database.py
│   ├── train_model.py
│   ├── evaluate.py
│   └── create_dataset.py
│
├── dataset/
│   ├── raw/
│   └── processed/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── models/
│   ├── linear_svm.pkl
│   ├── naive_bayes.pkl
│   └── tfidf_vectorizer.pkl
│
├── reports/
│
├── requirements.txt
├── README.md
└── .gitignore
```

*Note: The structure above shows the main project files. Your actual folder may contain additional files.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sushmaberlin15-bot/PhishShift.git
```

### 2. Open the Project Folder

```bash
cd PhishShift
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment (Windows PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

### Step 1: Start the Backend Server

Open the first terminal and execute:

```bash
python -m uvicorn backend.main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### Step 2: Start the Frontend Server

Open a second terminal and execute:

```bash
python -m http.server 5500 --directory frontend
```

Frontend URL:

http://127.0.0.1:5500

### Step 3: Use the Application

1. Open the frontend URL in your browser.
2. Enter an email or SMS message in the scanner.
3. Click the Scan button.
4. View the predicted status and risk level.
5. Check detected suspicious indicators.
6. View scan history and dashboard analytics.

## Machine Learning Models

PhishShift uses two Machine Learning algorithms:

**1. Linear Support Vector Machine (SVM)**

Used to classify message text based on TF-IDF features.

**2. Naive Bayes**

Used as an additional text classification model for comparison and evaluation.

**TF-IDF Vectorization** converts message text into numerical features for Machine Learning prediction.

## Rule-Based Detection

The application also checks for suspicious indicators such as:

- Verify your account
- Urgent action required
- Unusual sign in
- Account suspended
- Claim your reward
- Payment confirmation
- Password expired
- Immediate verification

These indicators are used along with the ML prediction to determine whether a message should be flagged for phishing or manual review.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend status |
| GET | `/health` | Health check |
| POST | `/scan` | Scan a message |
| GET | `/stats` | Dashboard statistics |
| GET | `/history` | Previous scan records |

## Database

PhishShift uses SQLite to store scan history.

The database records include:

- Scan ID
- Message content
- Detection status
- Prediction
- Risk level
- Model label
- Detection reasons
- Scan timestamp

## Dataset and Evaluation

The project uses a synthetic educational dataset containing 500 messages:

- 250 Phishing messages
- 250 Legitimate messages

The dataset is used for model training and evaluation. The reported evaluation results are based on this synthetic dataset and should not be interpreted as proof of real-world phishing detection accuracy.

## Limitations

- Detection results depend on the training dataset and model quality.
- Some legitimate messages may require manual review.
- Suspicious phrases alone do not confirm that a message is phishing.
- The application is an educational security project and should not replace professional security tools.

## Future Enhancements

- Integration with larger real-world phishing datasets.
- Improved detection of suspicious URLs.
- Advanced natural language processing techniques.
- Email security integration.
- Cloud deployment and monitoring.
- Improved model accuracy and robustness testing.

## Disclaimer

PhishShift is developed for educational and cybersecurity awareness purposes. Users should independently verify suspicious messages and avoid clicking unknown links or sharing confidential information.

## Author

**Sushma Berlin**

Artificial Intelligence and Data Science Student

Indra Ganesan College of Engineering

## GitHub Repository

[PhishShift – GitHub](https://github.com/sushmaberlin15-bot/PhishShift)
