# 🛡️ PhishShift – AI-Powered Phishing Message Risk Scanner

<p align="center">
  <b>🔐 Detect Suspicious Messages. Stay Safe Online.</b>
</p>

<p align="center">
  A Machine Learning-Based Web Application for Phishing Message Detection
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange?logo=scikitlearn" />
  <img src="https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />
</p>

---

## 🌟 About the Project

**PhishShift** is a Machine Learning-based web application developed to identify potentially suspicious phishing messages in emails and SMS.

The system combines **Machine Learning algorithms and rule-based detection** to analyze message content and classify it into three categories:

- 🔴 **PHISHING** – Potentially malicious message detected.
- 🟢 **LEGITIMATE** – No significant phishing indicators detected.
- 🟠 **MANUAL REVIEW** – Additional verification is recommended.

PhishShift provides an interactive dashboard where users can scan messages, view detection results, monitor statistics, and access previous scan history.

## ✨ Key Features

| Feature | Description |
|---|---|
| 🔍 Message Scanner | Analyze email and SMS messages |
| 🤖 ML Detection | Uses Linear SVM and Naive Bayes |
| 🚨 Rule-Based Detection | Identifies suspicious phrases and URL indicators |
| 📊 Dashboard Analytics | Displays scanning statistics and risk distribution |
| 📜 Scan History | Stores previous scan results |
| 🗄️ Database Integration | Uses SQLite for scan record storage |
| 🌙 Modern UI | Attractive dark-themed responsive interface |
| ⚡ Fast API | Backend powered by FastAPI |

## 🛠️ Technologies Used

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,html,css,js,sqlite,git,github,vscode" />
</p>

- **Programming Language:** Python
- **Frontend:** HTML, CSS, JavaScript
- **Backend:** FastAPI
- **Machine Learning:** Scikit-learn
- **Algorithms:** Linear Support Vector Machine (SVM), Naive Bayes
- **Text Vectorization:** TF-IDF
- **Database:** SQLite
- **Server:** Uvicorn
- **Version Control:** Git & GitHub

## 🧠 Machine Learning Approach

PhishShift uses two Machine Learning algorithms:

### 1️⃣ Linear Support Vector Machine (SVM)
Classifies message text using numerical features generated through TF-IDF vectorization.

### 2️⃣ Naive Bayes
Provides an additional text classification model for comparison and evaluation.

### 3️⃣ Rule-Based Detection
Checks messages for suspicious phrases and URL patterns.

**Examples of suspicious indicators:**
- ⚠️ Verify your account
- ⚠️ Urgent action required
- ⚠️ Unusual sign in
- ⚠️ Account suspended
- ⚠️ Claim your reward
- ⚠️ Payment confirmation
- ⚠️ Password expired
- ⚠️ Immediate verification

## 📂 Project Structure

```text
PhishShift/
│
├── 📁 backend/
│   ├── main.py
│   ├── scanner.py
│   ├── database.py
│   ├── train_model.py
│   ├── evaluate.py
│   └── create_dataset.py
│
├── 📁 dataset/
│   ├── 📁 raw/
│   └── 📁 processed/
│
├── 📁 frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── 📁 models/
│   ├── linear_svm.pkl
│   ├── naive_bayes.pkl
│   └── tfidf_vectorizer.pkl
│
├── 📁 reports/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

Follow these steps to run PhishShift locally.

### 📥 Step 1: Clone the Repository

```bash
git clone https://github.com/sushmaberlin15-bot/PhishShift.git
```

### 📁 Step 2: Navigate to the Project Folder

```bash
cd PhishShift
```

### 🐍 Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### 🔌 Step 4: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 📦 Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Run the Application

### 🖥️ Start the Backend

Open Terminal 1:

```bash
python -m uvicorn backend.main:app --reload
```

Backend URL: http://127.0.0.1:8000

API Documentation: http://127.0.0.1:8000/docs

### 🌐 Start the Frontend

Open Terminal 2:

```bash
python -m http.server 5500 --directory frontend
```

Frontend URL: http://127.0.0.1:5500

### 🎯 Start Scanning!

1. Open the dashboard in your browser.
2. Enter an email or SMS message.
3. Click the **Scan Message** button.
4. View the prediction and risk level.
5. Check suspicious indicators.
6. Explore scan history and analytics.

## 🔗 API Endpoints

| HTTP Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Backend status |
| GET | `/health` | Health check |
| POST | `/scan` | Analyze a message |
| GET | `/stats` | Dashboard statistics |
| GET | `/history` | Retrieve scan history |

## 📊 Dataset and Model Evaluation

The project uses a synthetic educational dataset containing **500 messages**:

- 🔴 250 Phishing messages
- 🟢 250 Legitimate messages

The dataset is used for training and evaluating the classification models.

⚠️ **Note:** Evaluation scores are based on this synthetic dataset. They do not guarantee equivalent accuracy on real-world phishing messages.

## 🔮 Future Enhancements

- 🌍 Integration with larger real-world phishing datasets.
- 🔗 Advanced suspicious URL analysis.
- 🧠 Improved Natural Language Processing techniques.
- 📧 Email security integration.
- ☁️ Cloud deployment and monitoring.
- 📈 Enhanced model robustness and performance.

## ⚠️ Disclaimer

PhishShift is developed for educational and cybersecurity awareness purposes. It is not a replacement for professional cybersecurity solutions. Users should independently verify suspicious messages and avoid clicking unknown links or sharing confidential information.

---

👩‍💻 Developed By

<p align="center">   <b>✨ Sushma Berlin ✨</b><br/>   Artificial Intelligence and Data Science Student<br/>   Indra Ganesan College of Engineering </p>

<p align="center">   🔗 <a href="https://github.com/sushmaberlin15-bot/PhishShift">GitHub Repository</a> </p>

<p align="center">   ⭐ If you find this project interesting, consider giving it a star! </p>

<p align="center">   <b>🛡️ PhishShift – Think Before You Click!</b> </p>
