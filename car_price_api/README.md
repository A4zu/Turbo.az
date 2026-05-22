# 🚗 Avtomobil Qiymət Proqnozu — FastAPI

Turbo.az məlumatları əsasında XGBoost modeli ilə avtomobil qiymətini proqnoz edən REST API.

---

## 📁 Fayl strukturu

```
car_price_api/
├── main.py                # FastAPI tətbiqi
├── requirements.txt       # Asılılıqlar
├── car_price_model.pkl    # ← Öz modelini bura qoy!
└── README.md
```

---

## 🚀 Qurulum və İşə Salma

### 1. Modeli hazırla
Notbukunda bu sətri icra et ki, model faylı yaransın:
```python
import joblib
joblib.dump(best_model, 'car_price_model.pkl')
```
Sonra `car_price_model.pkl` faylını `car_price_api/` qovluğuna köçür.

### 2. Asılılıqları quraşdır
```bash
pip install -r requirements.txt
```

### 3. Serveri işə sal
```bash
uvicorn main:app --reload
```

API indi `http://localhost:8000` ünvanında işləyir.

---

## 📖 API İstifadəsi

### Sağlamlıq yoxlaması
```bash
curl http://localhost:8000/health
```

### Qiymət proqnozu
```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Year": 2018,
    "Engine": 2.0,
    "Distance": 85000,
    "City": "Bakı",
    "Brand": "Toyota",
    "Model": "Camry"
  }'
```

**Cavab:**
```json
{
  "predicted_price": 28500.0,
  "currency": "AZN",
  "inputs_used": { ... }
}
```

### İnteraktiv Sənədlər (Swagger UI)
Brauzerini aç: `http://localhost:8000/docs`

---

## ☁️ Render.com-da Pulsuz Deploy

1. GitHub-da repo aç, faylları yüklə
2. [render.com](https://render.com) → New Web Service
3. Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
4. Environment: Python 3.11

---

## 🐳 Docker ilə Deploy (İxtiyari)

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t car-price-api .
docker run -p 8000:8000 car-price-api
```
