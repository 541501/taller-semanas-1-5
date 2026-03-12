import random

usuario_gana = 0
maquina_gana = 0

opciones = ["piedra", "papel", "tijera"]

while True:
    print("\n--- PIEDRA, PAPEL O TIJERA ---")
    usuario = input("Elige piedra, papel o tijera (o escribe salir): ").lower()

    if usuario == "salir":
        print("Juego terminado.")
        break

    if usuario not in opciones:
        print("Opción inválida. Intenta de nuevo.")
        continue

    maquina = random.choice(opciones)
    print("La máquina eligió:", maquina)

    if usuario == maquina:
        print("Empate")

    elif (usuario == "piedra" and maquina == "tijera") or \
         (usuario == "tijera" and maquina == "papel") or \
         (usuario == "papel" and maquina == "piedra"):
        print("Ganaste")
        usuario_gana += 1

    else:
        print("La máquina gana")
        maquina_gana += 1

    print("Marcador -> Usuario:", usuario_gana, "| Máquina:", maquina_gana)