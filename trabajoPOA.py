# Matriz de horas trabajadas: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
horas_semanales = [
    ["Ana", 8, 9, 8, 10, 7],
    ["Luis", 9, 9, 9, 9, 9],
    ["Carla", 8, 8, 8, 8, 8],
    ["Miguel", 10, 10, 10, 10, 10]
]

# Función para calcular total de horas y clasificación
def calcular_horas_total(matriz, umbral=40):
    resultados = []
    for fila in matriz:
        nombre = fila[0]
        horas = fila[1:]
        total = 0
        for h in horas:
            total += h
        # Clasificación según el umbral
        if total > umbral:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario Estándar"
        resultados.append([nombre, total, clasificacion])
    return resultados

# Llamar a la función y mostrar resultados
resumen = calcular_horas_total(horas_semanales)

print("Resumen semanal de horas trabajadas:")
for r in resumen:
    print(f"{r[0]}: {r[1]} horas - {r[2]}")