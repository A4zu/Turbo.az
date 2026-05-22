# Car Price Prediction
 predicting car prices based on Turbo.az data using XGBoost.

---

## File Structure

```
car_price_api/
├── main.py
├── requirements.txt
├── car_price_model.pkl
└── README.md
```

---

## Setup

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

API runs at `http://localhost:8000`

---

## Usage

**Health check:**
```bash
curl http://localhost:8000/health
```

**Predict price:**
```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"Year":2018,"Engine":2.0,"Distance":85000,"City":"Baku","Brand":"Toyota","Model":"Camry"}'
```

**Response:**
```json
{"predicted_price": 28500.0, "currency": "AZN"}
```

Swagger UI: `http://localhost:8000/docs`

---

## Deploy

**Render.com (free):** New Web Service → `uvicorn main:app --host 0.0.0.0 --port $PORT`

**Docker:**
```bash
docker build -t car-price-api .
docker run -p 8000:8000 car-price-api
```
