import streamlit as st 
import pandas as pd
import joblib 

#load saved model, scaler and expected columns
model = joblib.load("pkl files/KNN_heart_model.pkl")
scaler = joblib.load("pkl files/heart_scaler.pkl")
expected_columns = joblib.load("pkl files/heart_columns.pkl")

#collect user input
#use of pickle saved model
st.title("Heart Stroke prediction by Vansh❤️")
st.markdown("Provide the following details")
age = st.slider("Age",18,100,40)
sex = st.selectbox("SEX",['M','F'])
chest_pain = st.selectbox("Chest Pain Type",['ATA','NAP','TA','ASY'])
resting_bp = st.number_input("Resting Blood Pressure (mm Hg)", 80, 200, 120)
cholesterol = st.number_input("Cholesterol (mg/dL)", 100, 600, 200)
fasting_bs = st.selectbox("Fasting Blood Sugar > 120 mg/dL", [0, 1])
resting_ecg = st.selectbox("Resting ECG", ["Normal", "ST", "LVH"])
max_hr = st.slider("Max Heart Rate", 60, 220, 150)#slider-> 60-120 , 150 default
exercise_angina = st.selectbox("Exercise-Induced Angina", ["Y", "N"])
oldpeak = st.slider("Oldpeak (ST Depression)", 0.0, 6.0, 1.0) 
st_slope = st.selectbox("ST Slope", ["Up", "Flat", "Down"])#agr flat aagya toh up/down m put 0

#when button is clicked
if st.button("Predict"):
    
    #create a raw input dict
    raw_input = {
        'Age': age,
        'RestingBP': resting_bp,
        'Cholesterol': cholesterol,
        'FastingBS': fasting_bs,
        'MaxHR': max_hr,
        'Oldpeak': oldpeak,
        'Sex_' + sex: 1,
        'ChestPainType_' + chest_pain: 1,
        'RestingECG_' + resting_ecg: 1,
        'ExerciseAngina_' + exercise_angina: 1,
        'ST_Slope_' + st_slope: 1
    }
    
    #create input df
    input_df = pd.DataFrame([raw_input])
    
    #fill in missing cols with 0s
    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0
       
    #reorder cols     
    input_df = input_df[expected_columns]
    
    #scale the input features
    scaled_input = scaler.transform(input_df)
    
    #make prediction
    prediction = model.predict(scaled_input)
    
    #show result
    if prediction == 1:
        st.error("⚠️ High Risk of Heart Disease")
    else:
        st.success("✅ Low Risk of Heart Disease")

