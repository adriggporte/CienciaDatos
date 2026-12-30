# Ejemplo de como se debe de hacer una estandarización (z-score)
# Se debe de usar en caso de que no tengamos outliers grandes y no necesitemos el rango de 0 a 1
import pandas as pd

df = pd.DataFrame({"salario": [18000, 24000, 30000, 45000, 90000]})

media = df["salario"].mean()
std = df["salario"].std()
df["salario_z"] = (df["salario"] - media) / std

print(df["salario_z"].round(2).tolist())
# [-0.81, -0.6, -0.39, 0.12, 1.68]
