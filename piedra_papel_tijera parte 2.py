
import random


print("==============================")
print("     PIEDRA, PAPEL O TIJERA")
print("==============================")

opciones = ["piedra", "papel", "tijera"]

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

elif (jugador == "piedra" and computadora == "tijera") or \
     (jugador == "papel" and computadora == "piedra") or \
     (jugador == "tijera" and computadora == "papel"):

    print("\n¡Felicidades! Ganaste")

else:
    print("\nLa computadora gano")

print("\nFin de esta partida")
