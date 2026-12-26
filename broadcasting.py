# Ejemplo de broadcast
import numpy as np
matriz = np.array([[10, 20, 30],
                   [40, 50, 60]])

medias_col = matriz.mean(axis=0)   # [25. 35. 45.]  media por columna
centrada = matriz - medias_col     # broadcasting: resta por columna
print(centrada)
# [[-15. -15. -15.]
#  [ 15.  15.  15.]]
# axis=0 opera por columnas (a lo largo de las filas) y axis=1 por filas
# Vale igual para mean, max o cualquier agregación.
