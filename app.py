import streamlit as st
import pandas as pd
import joblib

pipeline = joblib.load("bodyfat_pipeline.pkl")

st.set_page_config(
    page_title="Body Fat Prediction",
    page_icon="🏋️",
    layout="wide"
)

st.title("🏋️ Body Fat Prediction System")
st.write("Enter your body measurements to predict your body fat percentage.")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=1)
    weight = st.number_input("Weight")
    height = st.number_input("Height")
    neck = st.number_input("Neck")
    chest = st.number_input("Chest")
    abdomen = st.number_input("Abdomen")
    hip = st.number_input("Hip")

with col2:
    thigh = st.number_input("Thigh")
    knee = st.number_input("Knee")
    ankle = st.number_input("Ankle")
    biceps = st.number_input("Biceps")
    forearm = st.number_input("Forearm")
    wrist = st.number_input("Wrist")

if st.button("🔮 Predict"):
    person = pd.DataFrame({
        "Age": [age],
        "Weight": [weight],
        "Height": [height],
        "Neck": [neck],
        "Chest": [chest],
        "Abdomen": [abdomen],
        "Hip": [hip],
        "Thigh": [thigh],
        "Knee": [knee],
        "Ankle": [ankle],
        "Biceps": [biceps],
        "Forearm": [forearm],
        "Wrist": [wrist]
    })

    prediction = pipeline.predict(person)[0]

    st.success(f"Predicted Body Fat: {prediction:.2f}%")

    st.subheader("💡 Personalized Recommendation")

    if prediction < 15:
        st.info("""
        🟢 Status: Low Body Fat

        Recommendations:
        - Maintain your current lifestyle.
        - Eat enough protein and calories.
        - Continue strength training to maintain muscles.
        """)
    elif prediction < 25:
        st.success("""
        🟢 Status: Healthy Body Fat

        Recommendations:
        - Keep a balanced diet.
        - Continue regular exercise.
        - Maintain good sleep and hydration.
        """)
    elif prediction < 32:
        st.warning("""
        🟡 Status: High Body Fat

        Recommendations:
        - Exercise regularly.
        - Reduce sugary and processed foods.
        - Focus on protein-rich meals.
        - Monitor your progress.
        """)
    else:
        st.error("""
        🔴 Status: Very High Body Fat

        Recommendations:
        - Start gradual lifestyle changes.
        - Follow a structured exercise plan.
        - Improve eating habits.
        - Consider professional guidance.
        """)
