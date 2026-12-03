# Casillas 1-10

while True:


    for i in range(jugadores):


        if saldo[i] <= 0:
            continue

        if turnos_perdidos[i] > 0:
            print(f"\n{nombres[i]} está en la cárcel y pierde el turno.")
            turnos_perdidos[i] -= 1
            continue


        input(f"\nTurno de {nombres[i]}. Pulsa ENTER para tirar el dado...")


        dado = random.randint(1, 6)


        print("Ha salido:")
        tirar_dado(dado)


        posiciones[i] += dado


        if posiciones[i] > 20:
            posiciones[i] -= 20
            saldo[i] += 100
            print(f"{nombres[i]} ha pasado por la salida y recibe 100€")


        print(f"{nombres[i]} está en la casilla {posiciones[i]}")


        # CASILLA 1
        if posiciones[i] == 1:
            print("INICIO")


        # CASILLA 2
        elif posiciones[i] == 2:
            print("PROPIEDAD")


            if propietario[2] is None:


                respuesta = input("¿Quieres comprarla por 100€? (s/n): ")


                if respuesta.lower() == "s" and saldo[i] >= 100:
                    saldo[i] -= 100
                    propietario[2] = i
                    print("Propiedad comprada")


            elif propietario[2] != i:


                saldo[i] -= 20
                saldo[propietario[2]] += 20


                print(f"Pagas 20€ a {nombres[propietario[2]]}")


        # CASILLA 3
        elif posiciones[i] == 3:
            print("PROPIEDAD")


            if propietario[3] is None:


                respuesta = input("¿Quieres comprarla por 120€? (s/n): ")


                if respuesta.lower() == "s" and saldo[i] >= 120:
                    saldo[i] -= 120
                    propietario[3] = i
                    print("Propiedad comprada")


            elif propietario[3] != i:


                saldo[i] -= 25
                saldo[propietario[3]] += 25


                print(f"Pagas 25€ a {nombres[propietario[3]]}")


        # CASILLA 4
        elif posiciones[i] == 4:
            print("IMPUESTOS")
            print("Toca pagar 75€")
            saldo[i] -= 75


        # CASILLA 5
        elif posiciones[i] == 5:
            print("CÁRCEL")
            turnos_perdidos[i] = 1
            print("Pierdes el próximo turno")


        # CASILLA 6
        elif posiciones[i] == 6:
            print("PANELES SOLARES")


            if propietario[6] is None:


                respuesta = input("¿Quieres comprarla por 150€? (s/n): ")


                if respuesta.lower() == "s" and saldo[i] >= 150:
                    saldo[i] -= 150
                    propietario[6] = i
                    print("Paneles solares comprados")


            elif propietario[6] != i:


                alquiler = 4 * dado

                if propietario[6] == propietario[13] and propietario[6] != None:
                    alquiler = 10 * dado


                saldo[i] -= alquiler
                saldo[propietario[6]] += alquiler


                print(f"Pagas {alquiler}€ a {nombres[propietario[6]]}")


        # CASILLA 7
        elif posiciones[i] == 7:
            print("PROPIEDAD - WELLINGTON")


            if propietario[7] is None:


                respuesta = input("¿Quieres comprarla por 100€? (s/n): ")


                if respuesta.lower() == "s" and saldo[i] >= 100:
                    saldo[i] -= 100
                    propietario[7] = i
                    print("Propiedad comprada")


            elif propietario[7] != i:


                saldo[i] -= 10
                saldo[propietario[7]] += 10


                print(f"Pagas 10€ a {nombres[propietario[7]]}")


        # CASILLA 8
        elif posiciones[i] == 8:
            print("PROPIEDAD - CAMBERRA")


            if propietario[8] is None:


                respuesta = input("¿Quieres comprarla por 120€? (s/n): ")


                if respuesta.lower() == "s" and saldo[i] >= 120:
                    saldo[i] -= 120
                    propietario[8] = i
                    print("Propiedad comprada")


            elif propietario[8] != i:


                saldo[i] -= 12
                saldo[propietario[8]] += 12


                print(f"Pagas 12€ a {nombres[propietario[8]]}")


        # CASILLA 9
        elif posiciones[i] == 9:
            print("IMPUESTOS")
            print("Toca pagar 100€")
            saldo[i] -= 100


        # CASILLA 10
        elif posiciones[i] == 10:
            print("PROPIEDAD DE LUJO - PRETORIA")


            if propietario[10] is None:


                respuesta = input("¿Quieres comprarla por 140€? (s/n): ")


                if respuesta.lower() == "s" and saldo[i] >= 140:
                    saldo[i] -= 140
                    propietario[10] = i
                    print("Propiedad comprada")


            elif propietario[10] != i:


                saldo[i] -= 14
                saldo[propietario[10]] += 14


                print(f"Pagas 14€ a {nombres[propietario[10]]}")

