# Loan Approval Prediction using Decision Tree

## Project Overview

This project is a Machine Learning application that predicts whether a loan application is likely to be approved or rejected based on applicant details. The model is built using the Decision Tree Classifier and deployed using Streamlit to provide an interactive and user-friendly web interface.

## Problem Statement

The objective of this project is to automate the loan approval process by analyzing applicant information such as income, loan amount, credit history, education, marital status, and property area. The trained model predicts whether the loan application should be approved or rejected.

## Features

- Data preprocessing and feature engineering
- Decision Tree Classifier for loan prediction
- Hyperparameter tuning using GridSearchCV
- Interactive Streamlit web application
- Prediction confidence percentage
- Confidence level display (High, Medium, Low)
- Model saved using Joblib for deployment

## Dataset Features

- Applicant Income
- Coapplicant Income
- Loan Amount
- Loan Amount Term
- Credit History
- Gender
- Married
- Dependents
- Education
- Self Employed
- Property Area

**Target Variable**

- Loan Status (Approved / Rejected)

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

## Machine Learning Workflow

1. Data Collection
2. Data Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Encoding
5. Train-Test Split
6. Decision Tree Model Training
7. Hyperparameter Tuning using GridSearchCV
8. Model Evaluation
9. Model Deployment using Streamlit

## Model Performance

- Algorithm: Decision Tree Classifier
- Hyperparameter Tuning: GridSearchCV
- Accuracy: 82%

## How to Run

```bash
git clone https://github.com/your-username/Loan-Approval-Prediction.git

cd Loan-Approval-Prediction

pip install -r requirements.txt

streamlit run app.py
```
