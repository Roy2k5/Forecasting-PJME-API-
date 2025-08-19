import pickle

import xgboost as xgb
from fastapi import FastAPI

import DataSchema

app = FastAPI(title="Forecasting API")
model = xgb.XGBRegressor()
model.load_model("xgb_model.json")


@app.get("/")
def home():
    return {"message": "Welcome to the Forecasting API!"}


@app.post("/forecast/predict")
def predict(data: DataSchema.DataSchema):
    data = [
        [
            data.dayofyear,
            data.hour,
            data.dayofweek,
            data.quarter,
            data.month,
            data.year,
            data.lag1,
            data.lag2,
            data.lag3,
        ]
    ]
    predict = model.predict(data)
    return {"prediction": predict.item()}
