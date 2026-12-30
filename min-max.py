# Ejemplo de como se debe de hacer una normalización (min-max)
# Se debe de usar en caso de que no tengamos outliers grandes y si necesitemos el rango de 0 a 1
import pandas as pd

df = pd.DataFrame({"edad": [18, 25, 34, 41, 60]})

minimo = df["edad"].min()
maximo = df["edad"].max()
df["edad_norm"] = (df["edad"] - minimo) / (maximo - minimo)

print(df["edad_norm"].round(2).tolist())
# [0.0, 0.17, 0.38, 0.55, 1.0]
