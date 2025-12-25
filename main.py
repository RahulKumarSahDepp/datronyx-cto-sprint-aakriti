from fastapi import FastAPI
import pandas as pd

app = FastAPI(title="Datronyx Churn Prediction API")

@app.get("/")
def read_root():
    return {"status": "Datronyx API Operational"}

@app.post("/predict")
async def predict(data: dict):
    # 1. Loading the trained artifact 
    # 2. Pre-processing input 
    # 3. Returning prediction
    pass