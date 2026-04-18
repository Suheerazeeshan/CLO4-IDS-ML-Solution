AI-Powered Intrusion Detection System (CLO4 Project)
Project Title

AI-Based Intrusion Detection System using Machine Learning

Objective

This project aims to build an Intrusion Detection System (IDS) using Machine Learning to classify network traffic as normal or malicious.
It is developed as part of Information Security (CLO 4) to demonstrate the use of AI in cybersecurity.

Real-World Scenario

At SecureNet Corp, traditional security tools such as firewalls are not sufficient to detect modern cyber attacks such as DDoS, brute-force attempts, and unauthorized access.

This system is designed to act as an intelligent layer that analyzes network traffic and detects anomalies using Machine Learning.

Dataset Used

CIC-IDS (Cleaned Version)

The dataset contains network traffic features such as:

Flow duration
Packet counts
Forward and backward traffic statistics
Label (Normal / Attack)
Technologies Used
Python
Pandas
NumPy
Scikit-learn
Imbalanced-learn (SMOTE)
Matplotlib
Seaborn
Streamlit
Pickle
Machine Learning Model

Algorithm Used: Random Forest Classifier

Reason for selection:

High accuracy on structured data
Handles complex feature relationships
Reduces overfitting using ensemble learning
System Workflow
Load dataset
Data preprocessing
Feature scaling
Handle class imbalance using SMOTE
Train Random Forest model
Evaluate performance
Save model using pickle
Deploy using Streamlit
Model Performance
High accuracy achieved on test data
Strong F1-score
Good recall for attack detection
ROC curve indicates strong classification ability
Application Features (Streamlit App)
Dashboard
Model overview
System status
Project description
Manual Prediction
Input network feature values
Output prediction:
Normal Traffic
Attack Detected
Batch Prediction
Upload CSV file
Predict multiple records
Download results as CSV
How to Run the Project
Install Dependencies
pip install -r requirements.txt
Run Streamlit App
streamlit run app.py
Run Notebook

Open the Jupyter Notebook and run all cells to:

Train model
Save model files
Evaluate results
Project Structure
CLO4-IDS-ML-Solution/
│
├── app.py
├── model.pkl
├── scaler.pkl
├── features.pkl
├── requirements.txt
├── notebook.ipynb
└── README.md
Future Enhancements
Deep learning-based IDS (LSTM/CNN)
Real-time packet capture integration
API deployment using Flask/FastAPI
Cloud deployment
Advanced feature engineering


References
Scikit-learn Documentation
CIC-IDS Dataset
Imbalanced-learn (SMOTE)
Python Official Documentation