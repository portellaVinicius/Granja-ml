import joblib
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
df = pd.read_csv("racao&peso.csv")


X = np.array(df[["Dias", "ConsumoGramas"]])
y = np.array(df["PesoEsperado"])


model = make_pipeline(
    PolynomialFeatures(degree=2),
    LinearRegression()
)
model.fit(X,y)
joblib.dump(model, "pesoEsperado.pkl")
def pesoPrevisto(dias, consumoGramas):


    X_new = np.array([[dias ,consumoGramas]])
    return model.predict(X_new)




