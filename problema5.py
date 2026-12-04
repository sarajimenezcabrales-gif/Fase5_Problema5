# Programa para calcular las horas trabajadas
# y clasificar la jornada laboral de cada recurso.

# Matriz con los datos de los recursos
# [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]

recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 8, 9, 8],
    ["Maria", 7, 8, 8, 7, 8],
    ["Pedro", 10, 9, 9, 9, 8]
]


# Funcion para calcular las horas y clasificar la jornada
def calcular_jornada(recurso):

    nombre = recurso[0]
    total_horas = 0

    # Recorrer las horas trabajadas de lunes a viernes
    for dia in range(1, 6):
        total_horas += recurso[dia]

    # Clasificar la jornada laboral
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return nombre, total_horas, clasificacion


# Mostrar los resultados
print("REPORTE DE HORAS TRABAJADAS")
print("--------------------------------------")

for recurso in recursos:

    nombre, total, clasificacion = calcular_jornada(recurso)

    print("Recurso:", nombre)
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("--------------------------------------")