import  pandas as pd

# Esta es la forma sencilla de leer un json, aunque puede dar problemas con diccionarios dentro de diccionarios
# La mejor forma seria leerlo con la libreria json y luego normalizarlo indicando
# record_path="" Que seria las listas intercas que se deben de convertir a filas
# meta="" Que sería los datos que si estan bien que qusieramos mantener en cada fila
df = pd.read_json("clientes.JSON")
print(df)
print(df.head(1))
# JSON anidado -> aplanar a columnas con json_normalize
registros = [
    {"id": 1, "perfil": {"ciudad": "Madrid", "edad": 34}},
    {"id": 2, "perfil": {"ciudad": "Bilbao", "edad": 41}}
]
plano = pd.json_normalize(registros)
print(plano.columns.tolist()) # ['id', 'perfil.ciudad', 'perfil.edad']

print(plano)
