# Fin_y_clasificación

        ganador = 0

        for j in range(1, jugadores):
            if saldo[j] > saldo[ganador]:
                ganador = j

        print("\n====================")
        print("FIN DE LA PARTIDA")
        print("Se han completado 20 rondas")
        print(f"El ganador es {nombres[ganador]}")
        print(f"Saldo final: {saldo[ganador]}€")
        print("====================")
        print("\nCLASIFICACIÓN FINAL")

        for i in range(jugadores):
            print(f"{nombres[i]}: {saldo[i]}€")

        break

    jugadores_activos = 0
    ganador = ""

    for j in range(jugadores):
        if saldo[j] > 0:
            jugadores_activos += 1
            ganador = nombres[j]

    if jugadores_activos == 1:
        print("\n====================")
        print("FIN DE LA PARTIDA")
        print(f"Ganador: {ganador}")
        print("====================")

        break