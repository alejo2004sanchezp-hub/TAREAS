
import random

print("==============================")
print("     PIEDRA, PAPEL O TIJERA")
print("==============================")

opciones = ["piedra", "papel", "tijera"]

victorias = 0
derrotas = 0
empates = 0

while True:

    print("\nSelecciona una opcion:")
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")

    while True:
        jugador = input("\nIngresa tu eleccion: ")

        if jugador == "1":
            jugador = "piedra"
            break
        elif jugador == "2":
            jugador = "papel"
            break
        elif jugador == "3":
            jugador = "tijera"
            break
        else:
            print("Opcion no valida. Intenta nuevamente.")

    computadora = random.choice(opciones)

    print("\nTu elegiste:", jugador)
    print("La computadora eligio:", computadora)

    if jugador == computadora:
        print("\nResultado: Empate")
        empates += 1

    elif (jugador == "piedra" and computadora == "tijera") or \
         (jugador == "papel" and computadora == "piedra") or \
         (jugador == "tijera" and computadora == "papel"):

        print("\n¡Felicidades! Ganaste")
        victorias += 1

    else:
        print("\nLa computadora gano")
        derrotas += 1

    print("\n========== MARCADOR ==========")
    print("Victorias:", victorias)
    print("Derrotas:", derrotas)
    print("Empates:", empates)

    continuar = input("\n¿Deseas jugar otra vez? (si/no): ").lower()

    while continuar != "si" and continuar != "no":
        continuar = input("Escribe si para continuar o no para salir: ").lower()

    if continuar == "no":
        break


print("\n==============================")
print("       RESULTADO FINAL")
print("==============================")
print("Victorias:", victorias)
print("Derrotas:", derrotas)
print("Empates:", empates)
print("\nGracias por jugar.")
