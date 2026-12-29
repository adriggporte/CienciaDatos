import pandas as pd

# Ejemplo de lectura de archivo csv con metodo  .read_csv()
df = pd.read_csv(
    "ventas.csv", # Ruta al archivo que vamos a leer
    sep=",",              # separador de columnas
    encoding="utf-8",     # tildes y eñes correctas
    decimal=".",          # separador decimal
    parse_dates=["fecha"]  # interpreta esa columna como fecha
)

# Podemos trabajar con archivos csv de forma ágil
print(df)

# También podemos escribir nuevos archivos csv
df.to_csv(
    "salida.csv",    # Nombre para el nuevo archivo de salida
    index=False                 # guardar sin la columna de índice
)
