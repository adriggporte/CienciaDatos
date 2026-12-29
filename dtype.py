# En este archivos veremos a controlar el manejo de los distintos tipos de datos en pandas

import pandas as pd

df = pd.DataFrame({
    "ciudad": ["Madrid", "Bilbao", "Madrid"],
    "ventas": ["1200", "800", "950"],   # llegaron como texto
    "nivel": ["alto", "bajo", "medio"]
})

print(df["ciudad"].value_counts()) # Muestra cuantas veces se repite un valor categórico
# Madrid     2
# Bilbao     1

print(df.dtypes)   # ciudad: object, ventas: object, nivel: object

# Convertir la columna de texto a número
df["ventas"] = pd.to_numeric(df["ventas"])
print(df["ventas"].dtype)   # int64

print("Resultado:")
print(df.dtypes)

# Con categorias ordenadas (en este caso orden alfabético)
from pandas.api.types import CategoricalDtype

orden = CategoricalDtype(categories=["bajo", "medio", "alto"], ordered=True)
df["nivel"] = df["nivel"].astype(orden)

print(df["nivel"] < "alto")   # ahora las comparaciones ordinales funcionan
# 0    False  (alto)
# 1     True  (bajo)
# 2     True  (medio)

# Aquí tenemos un ejemplo de como resolver un supuesto en el que tengamos valores NaN (Not a Number) en el DataFrame
import numpy as np

df = pd.DataFrame({"edad": [34, np.nan, 41, np.nan, 29]})

print(df["edad"].isna().sum())     # 2  -> cuántos nulos hay

# Estrategia 1: eliminar filas con nulos
limpio = df.dropna()
print(limpio["edad"].tolist())
# Estrategia 2: rellenar (imputar) con un valor, p. ej. la mediana
df["edad"] = df["edad"].fillna(df["edad"].median())
print(df["edad"].tolist())   # [34.0, 34.0, 41.0, 34.0, 29.0]

