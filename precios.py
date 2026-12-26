# EJEMPLO DE USO DE NumPy
# Poder operar sobre conjuntos sin utilizar bucles (vectorización)

import numpy as np

precios = np.array([100.0, 250.0, 80.0, 500.0])

con_iva = precios * 1.21          # multiplica cada elemento
rebaja = precios - 10             # resta a todos
total = precios.sum()             # 930.0
media = precios.mean()            # 232.5

print(con_iva)   # [121.  302.5  96.8 605. ]
