#FaSE 5 - PROBLEMA 1: Nivel de compromiso de sesiones
#Autor: Jean Pool Aguilera cantor - grupo 213022_962

# Realizar la matriz y enplicacion de cada elemento: [ID del cliete, duracion de la sesion(segundos), numero de clics]

sesiones = [
        ["C1", 200, 10],
        ["C2", 180, 10],
        ["C3", 59, 11],
        ["C4", 300, 2],
        ["C5", 60, 5],
]

#posicion de cada dato dentro de la fila
INDICE_ID = 0
INDICE_DURACION = 1
INDICE_CLICS = 2

# Limites del enunciado 
DURACION_ALTA = 180
DURACION_BAJA = 60
CLICS_ALTOS = 8
CLICS_BAJOS = 3

# FUNCIONES 

def clasificacion_compromiso (duracion,clics):
    """La funcion recibe dos numeros y segun estos numeros decide si el compromiso es alto, medio, bajo"""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"

def mostrar_informe (sesiones):
    """Muestra el informe de la matriz"""
    print("Informe de compromiso por sesion")
    for sesion in sesiones:
        id_cliente = sesion[INDICE_ID]
        duracion = sesion[INDICE_DURACION]
        clics = sesion[INDICE_CLICS]
        nivel = clasificacion_compromiso (duracion,clics)
        print(f"cliente {id_cliente}: {nivel}")

mostrar_informe(sesiones)