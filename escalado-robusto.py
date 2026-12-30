# Ejemplo de como se debe de hacer un escalado robusto
# Se debe de usar en caso de que tengamos outliers grandes y que el metodod SI mida distancias
# Si no mide distancias no hace falta escalar
# Cuando sea categórica lo que hace falta es codificar, no escalar.

import pandas as pd

df = pd.DataFrame({"gasto": [20, 22, 25, 28, 500]})   # un outlier claro

mediana = df["gasto"].median()
iqr = df["gasto"].quantile(0.75) - df["gasto"].quantile(0.25)
df["gasto_robusto"] = (df["gasto"] - mediana) / iqr

print(df["gasto_robusto"].round(2).tolist())

