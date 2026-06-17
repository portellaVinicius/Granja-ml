[README-granja-ml.md](https://github.com/user-attachments/files/29067180/README-granja-ml.md)
# 🐔 Granja-ml — Serviço de Previsão de Peso

Microserviço de Machine Learning que prevê o **peso esperado de aves** com base nos dias de criação e no consumo de ração. Faz parte do sistema [Granja Conectada](https://github.com/portellaVinicius/Granja-conectada).

---

## Como funciona

O modelo é treinado com dados históricos de ração e peso (`racao&peso.csv`). Dado o dia de criação e o consumo de ração em gramas, ele retorna o peso esperado do animal.

A previsão é exposta via API REST com FastAPI, permitindo que o backend Java consuma o resultado em tempo real.

```
[Backend Java] ──► GET /predict?dia=30&consumoGramas=500 ──► [FastAPI] ──► 1850.4
```

---

## Modelo

- **Algoritmo:** Regressão Polinomial (grau 2) com `scikit-learn`
- **Features:** `Dias` (dia de vida do animal), `ConsumoGramas` (ração consumida no dia)
- **Target:** `PesoEsperado` (em gramas)
- **Persistência:** modelo salvo em `pesoEsperado.pkl` com `joblib`

O grau polinomial 2 foi escolhido porque o crescimento de aves não é linear — ele acelera nos primeiros dias e desacelera ao se aproximar do peso adulto.

---

## Estrutura

```
Granja-ml/
├── regression.py      # Treina o modelo e salva o .pkl
├── main.py            # API FastAPI que serve as previsões
├── racao&peso.csv     # Dataset de treino
└── pesoEsperado.pkl   # Modelo treinado (gerado pelo regression.py)
```

---

## Como rodar

**1. Instalar dependências**
```bash
pip install fastapi uvicorn scikit-learn pandas numpy joblib
```

**2. Treinar o modelo** (só precisa rodar uma vez)
```bash
python regression.py
```

**3. Subir a API**
```bash
uvicorn main:app --reload
```

**4. Testar**
```
GET http://localhost:8000/predict?dia=30&consumoGramas=500
```

---

## Tecnologias

- Python 3.11+
- FastAPI
- scikit-learn
- pandas / numpy
- joblib

---

## Relacionado

- [Granja-conectada](https://github.com/portellaVinicius/Granja-conectada) — Backend principal em Java/Spring Boot que consome este serviço
