
import os

equipos = {}


def limpiar():
    os.system("cls")


def pausar():
    input("\nPresione ENTER para continuar...")


def crear_equipo():
    limpiar()

    nombre = input("Nombre del equipo: ").strip()

    if nombre in equipos:
        print("Ese equipo ya existe.")
        return

    ciudad = input("Ciudad: ")

    equipos[nombre] = {
        "ciudad": ciudad,
        "tecnica": {},
        "jugadores": [],
        "estadisticas": {
            "PJ": 0,
            "PG": 0,
            "PE": 0,
            "PP": 0,
            "GF": 0,
            "GC": 0,
            "TP": 0
        }
    }

    print("Equipo registrado correctamente.")


def registrar_tecnica():
    limpiar()

    nombre = input("Equipo: ")

    if nombre not in equipos:
        print("Equipo no encontrado.")
        return

    equipos[nombre]["tecnica"] = {
        "Director Tecnico": input("Director Tecnico: "),
        "Cuerpo Medico": input("Cuerpo Medico: "),
        "Fisioterapeuta": input("Fisioterapeuta: "),
        "Preparador Fisico": input("Preparador Fisico: "),
        "Preparador Arqueros": input("Preparador de Arqueros: ")
    }

    print("Planta tecnica registrada.")


def registrar_jugador():
    limpiar()

    equipo = input("Equipo: ")

    if equipo not in equipos:
        print("Equipo no encontrado.")
        return

    jugador = {
        "nombre": input("Nombre: "),
        "nacionalidad": input("Nacionalidad: "),
        "posicion": input("Posicion: "),
        "dorsal": input("Numero dorsal: "),
        "edad": int(input("Edad: "))
    }

    equipos[equipo]["jugadores"].append(jugador)

    print("Jugador registrado.")


def jugar_partido():
    limpiar()

    local = input("Equipo local: ")
    visitante = input("Equipo visitante: ")

    if local not in equipos or visitante not in equipos:
        print("Uno de los equipos no existe.")
        return

    if local == visitante:
        print("No puede jugar contra sí mismo.")
        return

    goles_local = int(input(f"Goles de {local}: "))
    goles_visitante = int(input(f"Goles de {visitante}: "))

    equipos[local]["estadisticas"]["PJ"] += 1
    equipos[visitante]["estadisticas"]["PJ"] += 1

    equipos[local]["estadisticas"]["GF"] += goles_local
    equipos[local]["estadisticas"]["GC"] += goles_visitante

    equipos[visitante]["estadisticas"]["GF"] += goles_visitante
    equipos[visitante]["estadisticas"]["GC"] += goles_local

    if goles_local > goles_visitante:

        equipos[local]["estadisticas"]["PG"] += 1
        equipos[local]["estadisticas"]["TP"] += 3

        equipos[visitante]["estadisticas"]["PP"] += 1

    elif goles_visitante > goles_local:

        equipos[visitante]["estadisticas"]["PG"] += 1
        equipos[visitante]["estadisticas"]["TP"] += 3

        equipos[local]["estadisticas"]["PP"] += 1

    else:

        equipos[local]["estadisticas"]["PE"] += 1
        equipos[visitante]["estadisticas"]["PE"] += 1

        equipos[local]["estadisticas"]["TP"] += 1
        equipos[visitante]["estadisticas"]["TP"] += 1

    print("Partido registrado correctamente.")


def consultar_equipo():
    limpiar()

    nombre = input("Nombre del equipo: ")

    if nombre not in equipos:
        print("Equipo no encontrado.")
        return

    equipo = equipos[nombre]

    print("\n===== INFORMACION DEL EQUIPO =====")
    print("Ciudad:", equipo["ciudad"])

    print("\n--- PLANTA TECNICA ---")
    for cargo, persona in equipo["tecnica"].items():
        print(f"{cargo}: {persona}")

    print("\n--- JUGADORES ---")
    for jugador in equipo["jugadores"]:
        print(
            f'{jugador["nombre"]} | '
            f'{jugador["posicion"]} | '
            f'Dorsal {jugador["dorsal"]}'
        )

    print("\n--- ESTADISTICAS ---")
    for clave, valor in equipo["estadisticas"].items():
        print(clave, ":", valor)


def tabla_posiciones():
    limpiar()

    ordenados = sorted(
        equipos.items(),
        key=lambda x: x[1]["estadisticas"]["TP"],
        reverse=True
    )

    print("===== TABLA DE POSICIONES =====")

    for pos, (nombre, datos) in enumerate(ordenados, start=1):
        print(
            pos,
            nombre,
            "-",
            datos["estadisticas"]["TP"],
            "PTS"
        )


while True:

    limpiar()

    print("===== LIGA BETPLAY =====")
    print("1. Crear equipo")
    print("2. Registrar planta tecnica")
    print("3. Registrar jugador")
    print("4. Programar partido")
    print("5. Consultar equipo")
    print("6. Tabla de posiciones")
    print("7. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        crear_equipo()

    elif opcion == "2":
        registrar_tecnica()

    elif opcion == "3":
        registrar_jugador()

    elif opcion == "4":
        jugar_partido()

    elif opcion == "5":
        consultar_equipo()

    elif opcion == "6":
        tabla_posiciones()

    elif opcion == "7":
        print("Hasta luego.")
        break

    else:
        print("Opcion invalida.")

    pausar()

