from fastapi import FastAPI
import pickle
import pandas as pd
from data_model import Water

app = FastAPI(
    title = "Water Potability Prediction",
    description = "Predicting water quality")

with open("D:\MLOPS-PROJECT\DT-Water-Project\model.pkl","rb") as f:
    model= pickle.load(f)

# creating the first endpoint - landing page

@app.get("/")
def index():
    return "Welcome to Water Potability Prediction FastAPI"

# creating second endpoint for prediction

@app.post("/predict")
def model_predict(water: Water):
    sample = pd.DataFrame({'ph': [water.ph],
                           'hardness':[water.Hardness],
                           'solids':[water.Solids],
                           'chloramines':[water.Chloramines],
                           'Sulfate':[water.Sulfate],
                           'Conductivity':[water.Conductivity],
                           'Organic_carbon': [water.Organic_carbon],
                           'trihalomethanes':[water.Trihalomethanes],
                           'turbidity':[water.Turbidity]})
    
    predicted_value = model.predict(sample)

    if predicted_value == 1:
        return "Water is consumable"
    else:
        return "Water is not consumable"
