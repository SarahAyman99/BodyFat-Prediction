import pandas as pd
import joblib
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression

df = pd.read_csv("bodyfat.csv")
df.columns = df.columns.str.strip()

X = df[['Age', 'Weight', 'Height', 'Neck', 'Chest', 'Abdomen', 
        'Hip', 'Thigh', 'Knee', 'Ankle', 'Biceps', 'Forearm', 'Wrist']]
y = df['BodyFat']

pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('model', LinearRegression())
])

pipeline.fit(X, y)
joblib.dump(pipeline, "bodyfat_pipeline.pkl")
print("Done!")