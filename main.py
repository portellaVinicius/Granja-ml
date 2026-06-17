
from fastapi import FastAPI
import joblib

app = FastAPI()

model = joblib.load("pesoEsperado.pkl")

@app.get("/predict")
def previsao(dia: int, consumoGramas: int):
    pred = model.predict([[dia, consumoGramas]])
    return float(pred[0])
