import pandas as pd

# Una serie es un array de valores los cuales permiten que los identifiquemos con un índice, al estilo de un mapa
# clave valor. Con la ventaja de poder hacer grandes operaciones matemáticas.
# Otra ventaja es que podemos acceder a los valores, por posicion y etiqueta
ventas = pd.Series([120, 340, 90], index=["ene", "feb", "mar"])
print(ventas["feb"])   # 340  -> acceso por etiqueta
print(ventas.iloc[1])  # 340 -> acceso por posicion

# Un DataFrame es un array 2d (matriz) que nos permite tener valores de diferentes tipos, tamaño dinámico,
# hacer operaciones de forma vectorizada y facil acceso (ej. df["ventas"] / df["clientes"] en una línea)
# hacer filtros directamente sobre el conuunto de una fila y acceso a datos tanto por etiqueta como posicion.
df = pd.DataFrame({
    "ciudad": ["Madrid", "Sevilla", "Bilbao"],
    "ventas": [1200, 800, 950],
    "clientes": [40, 25, 30]
})
# Nos permite hacer impresiones de forma limpia y para la mayoria de modificaciones no hace falta desarrollar
# la lógica
print(df)
#     ciudad  ventas  clientes
# 0   Madrid    1200        40
# 1  Sevilla     800        25
# 2   Bilbao     950        30
print()

# Cuando se suele recibir un DataFrame nuevo, para conocer su contenido se suelen realizar estas funciones:

print("Métodos para conocer un DataFrame:")
print("Primeras filas")
print(df.head(3))      # primeras filas
print("Filas y columnas")
print(df.shape)        # (3, 3) -> filas y columnas
print("Tipos de cada columna y valores no nulos")
print(df.info())     # tipos de cada columna y valores no nulos
print("Estadísticas de las columnas numéricas")
print(df.describe())   # estadísticas de las columnas numéricas
print("Nombres de las columnas")
print(df.columns)      # nombres de las columnas
print("Tipo de dato de una columna")
print(df["ventas"].dtype)  # int64

print()

# Extraer filas y columnas
print("Extraer filas y columnas:")
# De esta forma podemos sacar series de un DataFrame
print("Una columna (Series)")
print(df["ventas"] )             # una columna (Series)
# De esta forma podemos sacar DataFrames de un DataFrame padre
print("Varias columnas (DataFrame)")
print(df[["ciudad", "ventas"]])  # varias columnas (DataFrame)
print("Extraer fila con etiqueta 0")
print(df.loc[0])                 # fila con etiqueta 0
print("Extraer fila en posición 0")
print(df.iloc[0])                # fila en posición 0
print("Extraer celda de una fila con etiqueta y columna concreta")
print(df.loc[0, "ciudad"])       # 'Madrid' -> celda concreta
print("Extraer un DataFrame hijo de las dos primeras filas por posición")
print(df.iloc[0:2])              # primeras dos filas por posición

# Al igual que en NumPy, podemos filtrar DataFrames con máscaras booleanas
print("Filtro con máscaras booleanas")
# Ciudades con más de 900 en ventas
print(df[df["ventas"] > 900])

# Combinar condiciones: & (y), | (o), cada una entre paréntesis
mascara = (df["ventas"] > 900) & (df["clientes"] >= 30)
print(df[mascara])

# También podemos crear columnas nuevas a través de operaciones vectorizadas entre otras columnas
print("Nueva columna de operación vectorizada: ventas / clientes")
df["ticket_medio"] = df["ventas"] / df["clientes"]
print(df[["ciudad", "ticket_medio"]])
#     ciudad  ticket_medio
# 0   Madrid     30.000000
# 1  Sevilla     32.000000
# 2   Bilbao     31.666667
print("Resultado final:")
print(df)
