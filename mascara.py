# EJEMPLO de aplicación de máscara booleana para filtrar datos con los que si operar
import numpy as np

datos = np.array([12, 45, 7, 88, 23, 60])

print(datos[0])          # 12
print(datos[1:4])        # [45  7 88]

# Creamos un array de booleanos con la misma cantidad que datos para que cada valor indique si x elemento cumpla la condición
mascara = datos > 30     # [False  True False  True False  True]
print(datos[mascara])    # [45 88 60]  -> solo los que cumplen
print(datos[datos > 30].mean())  # 64.33  -> filtra y calcula a la vez .mean() calcula una media
