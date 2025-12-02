def calcular_promedio(n1, n2):
    """
    Calcula el promedio ponderado entre n1 y n2.
    Si alguna nota es menor que 5, aplica una penalización del 10%.
    """
    if n1 < 5 or n2 < 5:
        return (n1 + n2) / 2 * 0.9
    return n1 * 0.6 + n2 * 0.4


def determinar_estado(promedio):
    """
    Determina el estado del estudiante según el promedio.
    Devuelve 'APROBADO' si promedio >= 6, sino 'REPROBADO'.
    """
    if promedio >= 6:
        return "APROBADO"
    else:
        return "REPROBADO"


def procesar(datos):
    """
    Procesa una lista de registros de estudiantes.
    Cada registro es una tupla (nombre, nota1, nota2).
    Devuelve una lista de tuplas (nombre, promedio, estado).
    """
    resultados = []
    for registro in datos:
        nombre = registro[0]
        n1 = registro[1]
        n2 = registro[2]

        # Calcula el promedio usando la función extraída
        p = calcular_promedio(n1, n2)

        # Determina el estado según el promedio
        estado = determinar_estado(p)

        resultados.append((nombre, p, estado))
    return resultados


# Datos de prueba
lista = [
    ("Juan", 7, 5),
    ("Ana", 4, 3),
    ("Luis", 8, 9)
]

print(procesar(lista))

