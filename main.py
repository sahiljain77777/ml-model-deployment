import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel

# Initialize FastAPI
app = FastAPI(title="Iris ML Prediction API")

# Load trained model ONCE when application starts
model = joblib.load("model.pkl")

# Class labels
class_names = ["setosa", "versicolor", "virginica"]


# Define input schema
class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float


# Health check endpoint
@app.get("/")
def home():
    return {"message": "ML Model API is running!"}


# Prediction endpoint
@app.post("/predict")
def predict(data: IrisInput):

    # Convert input into DataFrame
    input_data = pd.DataFrame([{
        "sepal length (cm)": data.sepal_length,
        "sepal width (cm)": data.sepal_width,
        "petal length (cm)": data.petal_length,
        "petal width (cm)": data.petal_width
    }])

    # Model inference
    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]

    return {
        "prediction": int(prediction),
        "class": class_names[prediction],
        "confidence": float(max(probabilities))
    }
