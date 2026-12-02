# ❤️ Heart Disease Prediction Web App

A Machine Learning web application built with **Streamlit** and **Scikit-learn** that predicts the risk of heart disease based on patient clinical parameters.

## 📌 Overview
- **Dataset:** `heart.csv` (918 patient records, 11 input features + `HeartDisease` target)
- **Model Training & EDA:** Performed in `heart.ipynb` using `StandardScaler` and one-hot encoding, comparing multiple classifiers:
  - **Logistic Regression:** 86.96% accuracy (F1: 0.8857)
  - **KNN (deployed in app):** 86.41% accuracy (F1: 0.8815)
  - **Naive Bayes:** 85.33% accuracy (F1: 0.8683)
  - **SVM:** 84.78% accuracy (F1: 0.8679)
  - **Decision Tree:** 75.54% accuracy (F1: 0.7783)
- **Web App:** `app.py` provides an interactive Streamlit UI to enter patient metrics and predict **High Risk** or **Low Risk** of heart disease.

## 🩺 Input Features
- Age, Sex, Chest Pain Type (`ATA`, `NAP`, `TA`, `ASY`)
- Resting Blood Pressure, Cholesterol, Fasting Blood Sugar (`> 120 mg/dL`)
- Resting ECG (`Normal`, `ST`, `LVH`), Max Heart Rate
- Exercise-Induced Angina (`Y`/`N`), Oldpeak (ST Depression), ST Slope (`Up`, `Flat`, `Down`)

## 🛠️ Tech Stack
- Python
- Pandas, NumPy, Matplotlib, Seaborn
- Scikit-learn, Joblib
- Streamlit

## 🚀 Run Locally
1. Clone the repository:
   ```bash
   git clone https://github.com/vanshvj2005/Heart-disease-prediction.git
   cd Heart-disease-prediction
   ```
2. Install dependencies:
   ```bash
   pip install streamlit pandas joblib scikit-learn
   ```
3. Launch the app:
   ```bash
   streamlit run app.py
   ```
