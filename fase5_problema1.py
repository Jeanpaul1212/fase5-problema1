
# Fase 5 - Problema 1: Nivel de compromiso de sesiones
# Autor: Jean Pool Aguilera Cantor - Grupo 213022_962

# Cada fila: [ID del cliente, duración de la sesión (segundos), número de clics]
SESIONES = [
    ["C1", 200, 10],
    ["C2", 180, 10],
    ["C3", 59, 10],
    ["C4", 300, 2],
    ["C5", 60, 5],
]

# Posición de cada dato dentro de la fila
INDICE_ID = 0
INDICE_DURACION = 1
INDICE_CLICS = 2

# Límites que da el enunciado
DURACION_ALTA = 180
CLICS_ALTOS = 8
DURACION_BAJA = 60
CLICS_BAJOS = 3


def clasificar_compromiso(duracion, clics):
    """La funcion recibe dos numeros y segun estos numeros decide si el compromiso es alto medio o bajo"""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones):
    """muestra el informe de la matriz"""
    print("INFORME DE COMPROMISO POR SESIÓN")
    for sesion in sesiones:
        id_cliente = sesion[INDICE_ID]
        duracion = sesion[INDICE_DURACION]
        clics = sesion[INDICE_CLICS]
        nivel = clasificar_compromiso (duracion, clics)
        print(f"Cliente {id_cliente}: {nivel}")


mostrar_informe(SESIONES)