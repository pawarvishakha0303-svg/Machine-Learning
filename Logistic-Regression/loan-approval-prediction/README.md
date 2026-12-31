
# Loan Approval Prediction

Machine learning project to predict whether a loan will be approved or not.

## Dataset
- 614 records
- Target: Loan_Status (Y = Approved, N = Not Approved)

## Tech Stack
Python, Pandas, NumPy, Scikit-learn, Jupyter Notebook

## Steps
1. Cleaned missing values using mode and median
2. Converted text data into numbers using one-hot encoding
3. Split data into 80% train and 20% test
4. Scaled data using StandardScaler
5. Trained Logistic Regression model

## Model
Logistic Regression 

## Evaluation
Accuracy, Precision, Recall, F1 Score, Confusion Matrix

## How to Run
pip install pandas numpy scikit-learn matplotlib seaborn joblib
jupyter notebook loan_approval.ipynb
