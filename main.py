# Código intencionalmente desordenado ("espagueti") para practicar refactorización

def calcular_promedio(n1, n2):
    pass


def procesar(datos):
    resultados = []
    for registro in datos:
        nombre = registro[0]
        n1 = registro[1]
        n2 = registro[2]
        p = calcular_promedio(n1, n2)

        estado = determinar_estado(p)
        resultados.append((nombre, p, estado))
    return resultados


def determinar_estado(p) -> str:
    if p >= 6:
        estado = "APROBADO"
    else:
        estado = "REPROBADO"
    return estado

def procesar(datos):
    resultados = []
    for registro in datos:
        nombre = registro[0]
        n1 = registro[1]
        n2 = registro[2]
        p = calcular_promedio(n1, n2)
        estado = determinar_estado(p)
        resultados.append((nombre, p, estado))
    return resultados

lista = [
    ("Juan", 7, 5),
    ("Ana", 4, 3),
    ("Luis", 8, 9)
]

print(procesar(lista))
