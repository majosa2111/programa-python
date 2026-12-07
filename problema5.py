# [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]
horas_equipo = [
    ["Ana", 8, 9, 8, 8, 9],
    ["Luis", 8, 8, 8, 8, 8],
    ["Marta", 9, 9, 9, 8, 8],
    ["Carlos", 7, 8, 8, 7, 8]
]


def evaluar_jornada(horas_fila):
    total_horas = sum(horas_fila[1:])

    if total_horas > 40:
        jornada = "Sobretiempo"
    else:
        jornada = "Horario estándar"

    return total_horas, jornada


def mostrar_reporte(matriz):
    for persona in matriz:
        nombre = persona[0]
        total, jornada = evaluar_jornada(persona)
        print(f"Recurso: {nombre} | Total horas: {total} | Jornada: {jornada}")


mostrar_reporte(horas_equipo)
