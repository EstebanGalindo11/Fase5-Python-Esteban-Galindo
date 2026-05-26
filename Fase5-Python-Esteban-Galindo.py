# Nombre del estudiante: Esteban Galindo Correa
# Grupo: 751
# Programa: Ingenieria de Sistemas
# Codigo Fuente: autoria propia

# Matriz con los recursos y horas trabajadas
recursos = [
    ["Ana", 8, 8, 9, 8, 10],
    ["Luis", 7, 8, 8, 7, 8],
    ["Marta", 9, 9, 8, 9, 10],
    ["Carlos", 8, 7, 8, 8, 7]
]

# Función para calcular total de horas y clasificación
def calcular_jornada(horas):
    total_horas = sum(horas)

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estandar"

    return total_horas, clasificacion


# Mostrar resultados
print("REPORTE DE HORAS TRABAJADAS\n")

for recurso in recursos:

    nombre = recurso[0]
    horas_semana = recurso[1:]

    total, clasificacion = calcular_jornada(horas_semana)

    print("Nombre:", nombre)
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("----------------------------")