# Casillas 11-20


                # CASILLA 11
        elif posiciones[i] == 11:
            print("ROBO")
            print("Robas 50€ a cada jugador")


            for j in range(jugadores):
                if j != i:
                    if saldo[j] >= 50:
                        saldo[j] -= 50
                        saldo[i] += 50
                    else:
                        saldo[i] += saldo[j]
                        saldo[j] = 0


            print(f"{nombres[i]} ha robado dinero a cada rival")


        # CASILLA 12
        elif posiciones[i] == 12:
            print("PROPIEDAD - WASHINGTON DC")


            if propietario[12] is None:


                respuesta = input("¿Quieres comprarla por 160€? (s/n): ")


                if respuesta.lower() == "s" and saldo[i] >= 160:
                    saldo[i] -= 160
                    propietario[12] = i
                    print("Propiedad comprada")


            elif propietario[12] != i:


                saldo[i] -= 16
                saldo[propietario[12]] += 16


                print(f"Pagas 16€ a {nombres[propietario[12]]}")


        # CASILLA 13
        elif posiciones[i] == 13:
            print("AEROGENERADORES")


            if propietario[13] is None:


                respuesta = input("¿Quieres comprarla por 150€? (s/n): ")


                if respuesta.lower() == "s" and saldo[i] >= 150:
                    saldo[i] -= 150
                    propietario[13] = i
                    print("Aerogeneradores comprados")


            elif propietario[13] != i:


                alquiler = 4 * dado


                if (
                    propietario[6] is not None
                    and propietario[13] is not None
                    and propietario[6] == propietario[13]
                ):
                    alquiler = 10 * dado


                saldo[i] -= alquiler
                saldo[propietario[13]] += alquiler


                print(f"Pagas {alquiler}€ a {nombres[propietario[13]]}")


        # CASILLA 14
        elif posiciones[i] == 14:
            print("PROPIEDAD - OTTAWA")


            if propietario[14] is None:


                respuesta = input("¿Quieres comprarla por 180€? (s/n): ")


                if respuesta.lower() == "s" and saldo[i] >= 180:
                    saldo[i] -= 180
                    propietario[14] = i
                    print("Propiedad comprada")


            elif propietario[14] != i:


                saldo[i] -= 18
                saldo[propietario[14]] += 18


                print(f"Pagas 18€ a {nombres[propietario[14]]}")


        # CASILLA 15
        elif posiciones[i] == 15:
            print("PROPIEDAD DE LUJO - BLOEMFONTEIN")


            if propietario[15] is None:


                respuesta = input("¿Quieres comprarla por 200€? (s/n): ")


                if respuesta.lower() == "s" and saldo[i] >= 200:
                    saldo[i] -= 200
                    propietario[15] = i
                    print("Propiedad comprada")


            elif propietario[15] != i:


                saldo[i] -= 20
                saldo[propietario[15]] += 20


                print(f"Pagas 20€ a {nombres[propietario[15]]}")


        # CASILLA 16
        elif posiciones[i] == 16:
            print("RETROCEDE")


            dado_retroceso = random.randint(1, 6)


            print("Tiras el dado para retroceder. Ha salido:")
            tirar_dado(dado_retroceso)


            posiciones[i] -= dado_retroceso


            if posiciones[i] < 1:
                posiciones[i] += 20


            print(f"{nombres[i]} retrocede {dado_retroceso} casillas hasta la casilla {posiciones[i]}")


        # CASILLA 17
        elif posiciones[i] == 17:
            print("BANCO")
            print("Recibes 50€ por un ingreso inesperado")
            saldo[i] += 50


        # CASILLA 18
        elif posiciones[i] == 18:
            print("PROPIEDAD - TOKYO")


            if propietario[18] is None:


                respuesta = input("¿Quieres comprarla por 220€? (s/n): ")


                if respuesta.lower() == "s" and saldo[i] >= 220:
                    saldo[i] -= 220
                    propietario[18] = i
                    print("Propiedad comprada")


            elif propietario[18] != i:


                alquiler = 22


                if (
                    propietario[19] is not None
                    and propietario[19] == propietario[18]
                ):
                    alquiler = 44


                saldo[i] -= alquiler
                saldo[propietario[18]] += alquiler


                print(f"Pagas {alquiler}€ a {nombres[propietario[18]]}")


        # CASILLA 19
        elif posiciones[i] == 19:
            print("PROPIEDAD - PEKÍN")


            if propietario[19] is None:


                respuesta = input("¿Quieres comprarla por 240€? (s/n): ")


                if respuesta.lower() == "s" and saldo[i] >= 240:
                    saldo[i] -= 240
                    propietario[19] = i
                    print("Propiedad comprada")


            elif propietario[19] != i:


                alquiler = 24


                if (
                    propietario[18] is not None
                    and propietario[18] == propietario[19]
                ):
                    alquiler = 48


                saldo[i] -= alquiler
                saldo[propietario[19]] += alquiler


                print(f"Pagas {alquiler}€ a {nombres[propietario[19]]}")


        # CASILLA 20
        elif posiciones[i] == 20:
            print("SALIDA")
            saldo[i] += 100
            print(f"{nombres[i]} recibe 100€ por llegar a la salida")


        print(f"Saldo actual: {saldo[i]}€")

        if saldo[i] <= 0:
            print(f"{nombres[i]} ha quebrado y ha sido eliminado.")

            for casilla in range(len(propietario)):
                if propietario[casilla] == i:
                    propietario[casilla] = None
    
    rondas += 1