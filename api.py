import requests
import pandas as pd

url = "https://api.example.com/v1/ventas"
# Request pide los date http de la api
respuesta = requests.get(url, params={"pais": "ES"}, timeout=10)
respuesta.raise_for_status()   # lanza error si el estado no es 200

datos = respuesta.json()       # la respuesta JSON como lista/dict de Python

df = pd.json_normalize(datos["resultados"])
print(df.head())

# Métodos para comprobar la correcta carga amtes de analizar:
print(df.shape)            # ¿el número de filas cuadra?
print(df.dtypes)           # ¿los tipos son los correctos?
print(df.isna().sum())     # ¿cuántos nulos hay por columna?
