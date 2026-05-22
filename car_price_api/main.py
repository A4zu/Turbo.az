from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import joblib
import numpy as np
import pandas as pd
from pathlib import Path

app = FastAPI(
    title="Avtomobil Qiymət Proqnozu API",
    description="Turbo.az məlumatları əsasında avtomobil qiymətini proqnoz edir",
    version="1.0.0",
)

# Model yüklənməsi
MODEL_PATH = Path("car_price_model.pkl")
model = None

@app.on_event("startup")
def load_model():
    global model
    if not MODEL_PATH.exists():
        raise RuntimeError(f"Model faylı tapılmadı: {MODEL_PATH}")
    model = joblib.load(MODEL_PATH)
    print("Model uğurla yükləndi ✓")


# --- Input schema ---
class CarFeatures(BaseModel):
    Year: int = Field(..., example=2018, ge=1990, le=2026, description="İstehsal ili")
    Engine: float = Field(..., example=2.0, gt=0, description="Mühərrik həcmi (L)")
    Distance: float = Field(..., example=85000, ge=0, description="Yürüş məsafəsi (km)")
    City: str = Field(..., example="Bakı", description="Şəhər")
    Brand: str = Field(..., example="Toyota", description="Marka")
    Model: str = Field(..., example="Camry", description="Model")


class PredictionResponse(BaseModel):
    predicted_price: float
    currency: str = "AZN"
    inputs_used: dict


# --- Eyni feature engineering notbukdakı kimi ---
def build_features(car: CarFeatures) -> pd.DataFrame:
    age = 2026 - car.Year
    km_per_year = car.Distance / (age + 1)

    data = {
        "Year": [car.Year],
        "Engine": [car.Engine],
        "Distance": [car.Distance],
        "City": [car.City],
        "Brand": [car.Brand],
        "Model": [car.Model],
        "Age": [age],
        "Km_per_year": [km_per_year],
    }
    return pd.DataFrame(data)


@app.post("/predict", response_model=PredictionResponse)
def predict(car: CarFeatures):
    if model is None:
        raise HTTPException(status_code=503, detail="Model hələ yüklənməyib")

    df = build_features(car)

    try:
        prediction = float(model.predict(df)[0])
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Proqnoz xətası: {str(e)}")

    # Mənfi və ya çox böyük dəyərləri kəs
    prediction = max(3000.0, min(prediction, 300000.0))

    return PredictionResponse(
        predicted_price=round(prediction, 2),
        inputs_used=car.model_dump(),
    )


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": model is not None}


@app.get("/")
def root():
    return {
        "message": "Avtomobil Qiymət API-sinə xoş gəlmisiniz!",
        "docs": "/docs",
        "predict_endpoint": "/predict",
    }
