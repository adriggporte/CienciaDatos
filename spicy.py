import numpy as np
from scipy import stats

datos = np.array([12, 15, 15, 18, 21, 24, 90])

resumen = stats.describe(datos)
print(resumen.mean)      # 27.857...
print(resumen.minmax)    # (12, 90)
print(resumen.variance)  # varianza muestral

print(stats.mode(datos, keepdims=False).mode)  # 15 (valor más frecuente)
print(stats.iqr(datos))  # rango intercuartílico, robusto a outliers


# Distribución normal con media 0 y desviación 1
normal = stats.norm(loc=0, scale=1)

print(normal.pdf(0))       # 0.3989...  densidad en x=0
print(normal.cdf(1.96))    # 0.975      probabilidad acumulada
muestra = normal.rvs(size=1000, random_state=42)  # 1000 valores aleatorios
print(round(muestra.mean(), 2))   # ~0.02, cercano a la media teórica

# Estadnarizar valores a 0 (broadcasting)
temperaturas = np.array([18, 20, 22, 25, 30])
z = stats.zscore(temperaturas)
print(np.round(z, 2))   # [-1.19 -0.72 -0.24  0.48  1.67]