# Prediction PJME App with XGBoost and FastAPI ⚡
This project is a simple API built with FastAPI to deploy an XGBoost prediction model. The main goal is to demonstrate how to integrate a machine learning model into a modern web service, allowing other applications to quickly send requests and receive predictions.

## 1. Make sure you have the following components installed 🛠️

    Python  3.10+

    pip

## 2. Installation ⚙️
First, clone the project repository to your machine:

```
git clone https://github.com/Roy2k5/Forecasting-PJME-API-.git
cd Forecasting-PJME-API-
```

Next, Create a virtual environment and install dependencies from the requirements.txt file.

## 3. How to Use 🚀 
Run the following command in your terminal to start the server:
```
uvicorn app:app --reload
```
Once the server is running, you can access the following paths:

    Interactive Swagger UI documentation: http://127.0.0.1:8000/docs

    ReDoc documentation: http://127.0.0.1:8000/redoc

## 4. API Endpoints 🌐
POST /forecast/predict/
```
    Functionality: Receives input data and returns a prediction from the model.

    Request Body: The data should be sent as JSON, matching the Pydantic model defined in DataSchema.py.

    {
        "dayofyear": 0,
        "hour": 0,
        "dayofweek": 0,
        "quarter": 0,
        "month": 0,
        "year": 0,
        "lag1": 0,
        "lag2": 0,
        "lag3": 0
    }

    Response Body: Returns the prediction result.

    {
        "prediction": 0.75
    }
```
