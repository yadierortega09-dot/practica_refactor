# Código intencionalmente desordenado ("espagueti") para practicar refactorización

def procesar(datos):
    resultados = []
    for registro in datos:
        nombre = registro[0]
        n1 = registro[1]
        n2 = registro[2]
        if n1 < 5 or n2 < 5:
            p = (n1 + n2) / 2 * 0.9
        else:
            p = n1*0.6 + n2*0.4
        if p >= 6:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"
        resultados.append((nombre, p, estado))
    return resultados

lista = [
    ("Juan", 7, 5),
    ("Ana", 4, 3),
    ("Luis", 8, 9)
]

print(procesar(lista))
