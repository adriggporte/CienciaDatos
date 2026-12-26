# Prueba con librería NumPy
import numpy as np # se importa como np por convención

a = np.array([1, 2, 3, 4, 6]) # crear un array básico
ceros = np.zeros((2, 3))          # matriz 2(filas)x3(columnas) de ceros
rango = np.arange(0, 10, 2)       # [0 2 4 6 8]
lineal = np.linspace(0, 1, 5)     # 5 valores entre 0 y 1

print(a.shape)    # (4,)  -> forma del array (cantidad de elementos)
print(a.dtype)    # int64 -> tipo de dato
print(ceros)
print(ceros.ndim) # 2     -> número de dimensiones (filas)
