# 💳 Credit Card Fraud Detection System

A machine learning-based fraud detection system that predicts whether a credit card transaction is legitimate or fraudulent using imbalanced classification techniques, SMOTE, Random Forest, fraud alert simulation, and a premium Flask-based Level 2 dashboard.

---

## 🚀 Project Overview

Credit card fraud is one of the major problems in digital banking and fintech systems. Fraudulent transactions are usually very rare compared to normal transactions, but they can cause serious financial loss.

This project analyzes transaction data and predicts whether a transaction is:

- ✅ Legitimate Transaction
- 🚨 Fraudulent Transaction

The system also provides a premium Flask dashboard to visualize fraud patterns, transaction risk, fraud alerts, and live transaction prediction.

---

## 🎯 Objective

The objective of this project is to build an end-to-end fraud detection system that can:

- Detect suspicious credit card transactions
- Handle imbalanced fraud data
- Train a machine learning model
- Generate fraud alerts
- Visualize fraud insights
- Simulate real-world banking fraud detection
- Provide a premium Flask-based dashboard

---

## 🧠 Problem Statement

Fraud detection is a challenging machine learning problem because fraud transactions are very rare compared to normal transactions.

Normal transactions are very high in number, while fraud transactions are very low in number. Because of this imbalance, accuracy alone is not enough.

A model can get high accuracy by predicting every transaction as normal, but that would fail to detect fraud.

So this project focuses on:

- Precision
- Recall
- F1-score
- Confusion Matrix
- Fraud Probability
- Fraud Alert Simulation

---

## 🏦 Real-World Use Case

Banks and fintech companies use fraud detection systems to:

- Monitor transactions
- Detect abnormal spending behavior
- Stop unauthorized payments
- Protect customer accounts
- Reduce financial losses
- Trigger real-time fraud alerts

This project simulates the same workflow using a synthetic credit card transaction dataset.

---

## 🔄 Project Workflow

Transaction Dataset
        ↓
Data Cleaning
        ↓
Feature Scaling
        ↓
Class Imbalance Handling using SMOTE
        ↓
Model Training using Random Forest
        ↓
Fraud Prediction
        ↓
Fraud Alert Generation
        ↓
Flask Dashboard Visualization

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Imbalanced-learn
- Random Forest Classifier
- SMOTE
- Matplotlib
- Seaborn
- Flask
- HTML
- CSS
- JavaScript
- Chart.js
- Joblib

---

## 🤖 Machine Learning Model

The project uses a Random Forest Classifier because it works well for classification problems and can handle non-linear patterns in transaction data.

### Techniques Used

- Data loading
- Data cleaning
- Feature scaling
- Train-test split
- SMOTE for imbalance handling
- Random Forest model training
- Model evaluation
- Fraud alert simulation
- Dashboard visualization

---

## ⚙️ Project Structure

Credit-Card-Fraud-Detection/
│
├── data/
│   └── creditcard.csv
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── model.py
│   ├── evaluate.py
│   ├── visualize.py
│   └── simulation.py
│
├── models/
│   ├── fraud_model.pkl
│   ├── scaler.pkl
│   └── feature_columns.pkl
│
├── outputs/
│   ├── predictions.csv
│   └── fraud_alerts.csv
│
├── images/
│   ├── class_distribution.png
│   ├── confusion_matrix.png
│   ├── precision_recall_curve.png
│   ├── feature_importance.png
│   └── dashboard_preview.png
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── dashboard.js
│
├── app.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md

---

## 📊 Dataset

This project uses a synthetic credit card fraud dataset.

Dataset file location:

data/creditcard.csv

Dataset columns:

- Time
- V1
- V2
- V3
- V4
- V5
- Amount
- Class

Target column:

Class

Where:

0 → Legitimate Transaction  
1 → Fraudulent Transaction

Note: The dataset is not uploaded to GitHub because the data folder is ignored in .gitignore. Place the dataset manually inside the data folder before running the project.

---

## ✨ Dashboard Features

The Flask Level 2 dashboard includes:

- Premium dark UI
- Sidebar navigation
- Fraud risk KPI cards
- Total transaction analytics
- Fraud transaction count
- Normal transaction count
- Average transaction amount
- Fraud risk percentage
- Class distribution chart
- Average amount comparison chart
- Transaction risk segment chart
- Live transaction prediction form
- Fraud probability output
- Recent fraud alerts table

---

## 📈 Visual Analytics

The system generates the following visual outputs:

- Class distribution chart
- Confusion matrix
- Precision-recall curve
- Feature importance chart

These are saved inside the images folder.

---

## 📌 Output Files

After running the project, the following files are generated:

models/fraud_model.pkl
models/scaler.pkl
models/feature_columns.pkl

outputs/predictions.csv
outputs/fraud_alerts.csv

images/class_distribution.png
images/confusion_matrix.png
images/precision_recall_curve.png
images/feature_importance.png

---

## 🧪 Model Evaluation

The model is evaluated using:

- Classification report
- Precision
- Recall
- F1-score
- Confusion matrix
- Precision-recall curve

For fraud detection, recall is very important because missing a fraud transaction can cause financial loss.

---

## 🚨 Fraud Alert Simulation

The project simulates a real-world fraud alert system.

Whenever the model predicts a transaction as fraud, that transaction is saved inside:

outputs/fraud_alerts.csv

This simulates how banks and fintech companies generate fraud alerts.

---

## 🛠️ Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/Credit-Card-Fraud-Detection-System.git
cd Credit-Card-Fraud-Detection-System

Create virtual environment:

python -m venv venv

Activate virtual environment:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

---

## ▶️ Run ML Pipeline

First run the machine learning pipeline:

python main.py

This will:

- Load the dataset
- Clean the data
- Scale features
- Handle imbalance using SMOTE
- Train the Random Forest model
- Save the trained model
- Generate evaluation results
- Save fraud alerts
- Generate visual graphs

---

## 🌐 Run Flask Dashboard

After running main.py, start the Flask app:

python app.py

Then open this URL in your browser:

http://127.0.0.1:5000

---

## 🖥️ Dashboard Preview

![Dashboard Preview](images/dashboard_preview.png)

---

## 📸 Screenshots


### Prediction

![Prediction](images/prediction.png)



---

## 📦 Requirements

pandas
numpy
matplotlib
seaborn
scikit-learn
imbalanced-learn
joblib
flask

---

## 🔥 Key Learnings

Through this project, I learned:

- How fraud detection systems work
- How to handle imbalanced datasets
- Why accuracy is not enough in fraud detection
- How to use SMOTE
- How to train a Random Forest model
- How to evaluate fraud detection models
- How to generate fraud alerts
- How to build a Flask ML dashboard
- How to structure an ML project for GitHub

---

## 🚀 Future Improvements

- Add FastAPI scoring API
- Add real-time transaction streaming simulation
- Add database support
- Add user authentication
- Add SHAP explainability
- Add email or SMS fraud alerts
- Add Docker support
- Add cloud deployment
- Add advanced ML models like XGBoost or LightGBM

---

## 📌 GitHub Repository Details

Repository Name:

Credit-Card-Fraud-Detection-System

Repository Description:

A machine learning-based credit card fraud detection system with SMOTE, Random Forest, fraud alert simulation, and a premium Flask dashboard for banking analytics.

---

## 🧾 Push Project to GitHub

Run these commands:

git init
git add .
git commit -m "Initial commit - Credit Card Fraud Detection System"

git branch -M main
git remote add origin https://github.com/Faizan-Sheikh159/Credit-Card-Fraud-Detection-System.git
git push -u origin main



---

## 👨‍💻 Author

Developed by Faizan Sheikh

This project is created as a portfolio-ready machine learning project for Data Science, Machine Learning, and Banking Analytics roles.

---

## ⭐ Show Your Support

If you found this project useful, consider giving it a star on GitHub.