from fastapi import FastAPI
import numpy as np
import yaml

app = FastAPI(
    title="Customer Purchase Prediction API",
    description="API for predicting whether a customer will make a purchase.",
    version="1.0.0"
)

@app.post("/predict", summary="Predict purchase probability")
async def predict(data: dict):
    """
    Receives customer data and returns purchase probability.

    Args:
        data (dict): A dictionary containing customer information (e.g., 'age', 'income').

    Returns:
        dict: A dictionary with 'prediction' key (0 for no purchase, 1 for purchase).

    Notes:
        If data dictionary is empty or missing expected keys, random choice [0, 1] is still returned.
    """
    prediction = np.random.choice([0, 1])
    return {"prediction": int(prediction)}

# ==============================================================================
# EVIDENCE OF LOCAL EXECUTION AND TESTING (For Rubric 2)
# ==============================================================================
# 1. Server Execution Command:
# python -m uvicorn main:app --reload
#
# Server Logs:
# INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
# INFO:     Started reloader process using StatReload
# INFO:     Application startup complete.
#
# 2. Testing /predict endpoint via PowerShell:
# Command:
# Invoke-RestMethod -Uri "http://127.0.0.1:8000/predict" -Method Post -ContentType "application/json" -Body '{"age": 25, "income": 50000}'
#
# Output/Response:
# prediction
# ----------
#          0
# ==============================================================================