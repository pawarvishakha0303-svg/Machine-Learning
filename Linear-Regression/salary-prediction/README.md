Salary Prediction
💰 Salary Prediction using Linear Regression

Predict employee salary based on Years of Experience using Simple Linear Regression.  

 📌 Project Overview
This project builds a Machine Learning model that predicts Salary from YearsExperience. 

It covers the complete ML workflow: Data Loading → EDA → Train-Test Split → Model Training → Prediction → Evaluation.

📂 Dataset
- File: Salary_Data.csv  
- Rows:30
- Columns:   
    - YearsExperience - Input Feature (X)  
    - Salary- Target Variable (y) 

🛠️ Tech Stack
- Python    
- Pandas   
- NumPy  
- Matplotlib  
- Scikit-Learn

 ⚙️ Steps Followed
1. Loaded dataset using Pandas
2. Checked data with head(), info(), describe() 
3. Checked for null values - No missing values  
4. Split data: X = YearsExperience, y = Salary
5. Train-Test Split: 80% Train (24 rows) / 20% Test (6 rows)
6. Trained LinearRegression() model
7. Predicted salary on test data

 📊 Results
- MAE: 6286.45
- RMSE: 7059.04  

Model predicts salary with an average error of ~₹6,286, which is good for this small dataset.

▶️ How to Run
bash
pip install pandas numpy matplotlib scikit-learn
jupyter notebook 
