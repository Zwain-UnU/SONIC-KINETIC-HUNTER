#  fisica.py — Lógica de cálculos físicos para los ejemplos

GRAVEDAD = 9.81

# Estática 
def calcular_momento(fuerza, distancia):
    return fuerza * distancia

def calcular_peso(masa):
    return masa * GRAVEDAD

def calcular_fuerza_elastica(k, x):
    return k * x

# Cinemática 
def calcular_velocidad_mru(d, t):
    return d / t

def calcular_distancia_mrua(vi, a, t):
    return (vi * t) + (0.5 * a * (t ** 2))

def calcular_velocidad_final(vi, a, t):
    return vi + (a * t)

# Dinámica
def calcular_fuerza_neta(m, a):
    return m * a

def calcular_energia_cinetica(m, v):
    return 0.5 * m * (v ** 2)

def calcular_trabajo(f, d):
    return f * d

#  Electricidad y Magnetismo 
def calcular_voltaje_ohm(i, r):
    return i * r

def calcular_potencia_electrica(v, i):
    return v * i

def calcular_resistencia_paralelo(r1, r2):
    return 1 / ((1 / r1) + (1 / r2))