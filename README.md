





https://github.com/user-attachments/assets/49fc42c5-b0e7-4eef-967d-9cacf29414f7

Body Fat Percentage Prediction System

An end-to-end Machine Learning web application deployed live, designed to predict body fat percentage from body circumference measurements and provide personalized wellness recommendations.

Live Demo: https://bodyfat-prediction-z9mb7dcfr9vjkpexxs7u4e.streamlit.app/
---
->Problem Statement
Estimating body fat percentage accurately often requires specialized, expensive equipment like hydrostatic weighing or DEXA scans, which are not readily accessible to the general public. Traditional metrics like Body Mass Index (BMI) fail to distinguish between muscle mass and fat mass. 

This project addresses this challenge by leveraging Machine Learning to deliver a low-cost, accessible, and fast alternative that accurately estimates body fat percentage using standard tape-measure body circumferences.
---
->Dataset Overview
The model is trained on the standard Body Fat Dataset (bodyfat.csv), which contains accurate estimates of body fat along with various body circumference measurements.

Target Variable: BodyFat (Percentage of body fat)
Input Features (13 Features):
- Demographics: Age
- General Metrics: Weight, Height
- Body Circumferences: Neck, Chest, Abdomen, Hip, Thigh, Knee, Ankle, Biceps, Forearm, Wrist
---
->Key Results and Model Performance
We trained and evaluated multiple Machine Learning algorithms to build an optimal deployment pipeline. 
- Primary Model: Linear Regression with StandardScaler feature scaling.
- Model Evaluation Metrics: High R2 score, low Mean Absolute Error (MAE), and minimal Root Mean Squared Error (RMSE).
---
->Features and Functionality
- Interactive Web Interface: Streamlit-powered dashboard for effortless data entry.
- End-to-End Pipeline: Unified Scikit-Learn Pipeline (StandardScaler + LinearRegression) serialized via Joblib to prevent data leakage.
- Personalized Health Insights: Categorizes predicted body fat percentage into categories (Low, Healthy, High, Very High) with actionable lifestyle advice.
---
->Tech Stack
- Language: Python 3.x
- Machine Learning: Scikit-Learn, Pandas, NumPy
- Model Serialization: Joblib
- Web Framework: Streamlit
- Deployment: Streamlit Community Cloud / Render
---
->Project Structure
BodyFat_Project/
|-- app.py               # Streamlit web interface script
|-- train.py                # Model training and pipeline generation script
|-- bodyfat_pipeline.ipynb              # Exploratory Data Analysis & Model Building Notebook
|-- bodyfat.csv             # Training Dataset
|-- bodyfat_pipeline.pkl               # Serialized ML Pipeline artifact
|-- README.md                  # Project documentation
---
->How to Run Locally
1. Prerequisites
Install the required dependencies:
pip install streamlit pandas scikit-learn joblib
2. Train the Model
To train the model and output the bodyfat_pipeline.pkl artifact:
python train.py
3. Launch the Web App
Run the Streamlit app locally:
python -m streamlit run app.py
---
->Team Members
- Dalia Mohamed Zaki
- Malak Mohamed Said
- Hana Hani Mostafa
- Sama Mohsen Hussien
- Sarah Mohamed Ayman
