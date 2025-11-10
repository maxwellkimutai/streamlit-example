import pickle

import numpy as np
import streamlit as st

# Load the pre-trained model
try:
  loaded_model = pickle.load(open('trained_model.sav', 'rb'))
except FileNotFoundError:
  st.error("Model file not found. Please ensure 'trained_model.sav' is in the correct directory.")
  st.stop()
  
# Application title
st.title('Diabetes Prediction Web App')
st.write("""
  This app predicts whether a person has diabetes based on their health parameters.
  Fill in the information below and click 'Predict diabetes' to see the result.
""")

# Collect input data
def get_user_input():
    Pregnancies = st.number_input('Number of Pregnancies', min_value=0, max_value=20, value=0)
    Glucose = st.number_input('Glucose Level', min_value=0, max_value=200, value=120)
    BloodPressure = st.number_input('Blood Pressure (mm Hg)', min_value=0, max_value=150, value=70)
    SkinThickness = st.number_input('Skin Thickness (mm)', min_value=0, max_value=100, value=20)
    Insulin = st.number_input('Insulin Level (mu U/ml)', min_value=0, max_value=900, value=79)
    BMI = st.number_input('BMI (Body Mass Index)', min_value=0.0, max_value=70.0, value=25.0)
    DiabetesPedigreeFunction = st.number_input('Diabetes Pedigree Function', min_value=0.0, max_value=2.5, value=0.5)
    Age = st.number_input('Age', min_value=1, max_value=120, value=30)

    # Prediction section
    if st.button('Predict diabetes'):
        input_data = np.array([[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]])
        prediction = loaded_model.predict(input_data)

        if prediction[0] == 1:
            st.error('The person is likely to have diabetes.')
        else:
            st.success('The person is unlikely to have diabetes.')
            
    # Custom button style
    st.markdown("""
        <style>
        .stButton>button {
            background-color: #4CAF50;
            color: white;
            padding: 10px 24px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
        }
        .stButton>button:hover {
            background-color: #45a049;
        }
        </style>
        """, unsafe_allow_html=True)
    
get_user_input()