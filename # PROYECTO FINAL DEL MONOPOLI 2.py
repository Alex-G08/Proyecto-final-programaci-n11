# PROYECTO FINAL DEL MONOPOLI
# Realizado por: Alex Gude, Adrián Seijas, Martín Prieto, Nina Hong Bermúdez, Mateo Abelleira


import random

import os

from Biblioteca_monopoly import Casilla, limpiar, tirar_dado


# Inicio
print("\t ***INSTRUCCIONES***")
print(" Es una versión reducida del monopoli original")
print(" Pueden jugar de 2 a 4 jugadores")
print(" El total de casillas es de 20")
print(" Cada jugador empieza con 500€ de saldo")
print(" Al pasar por la salida 100€")
print(" Puedes comprar propiedades cuando caigas en ellas")
print(" Si otro jugador cae en tu propiedad te tiene que pagar el alquiler")
print(" Gana el jugador que tenga más dinero despues de finalizar 20 rondas o el que siga con dinero")
print("\n\t ***TIPOS DE CASILLAS***")
print(" Propiedades:  Se pueden comprar")
print("Paneles solares: Se puede comprar (A la par con aerogeneradores)")
print(" Impuestos1:  Pagas 75€")
print(" Impuestos2:  Pagas 100€")
print(" Cárcel:  Pierdes un turno")
print(" Retrocede:  Retrocedes un número aleatorio de casillas")
print("Aerogeneradores: Se puede comprar (A la par con paneles solares)")
print(" Propiedad de lujo:  Propiedad pero más cara y de calidad")
print(" Robo:  Tomas 50€ de cada jugador")
print(" Hotel:  Se puede comprar y cada jugador que pase por esta tiene que pagar 30€ por pasar el turno")
print(" Banco:  Recibes 50€ por un ingreso inesperado")


print("\n\t ***INICIO DEL PROGRAMA***")
jugadores = input("Introduce el número de jugadores: ")


while not jugadores.isdigit() or int(jugadores) < 2 or int(jugadores) > 4:
    print("No se puede jugar con", jugadores, "jugador(es)")
    jugadores = input("Vuelva a insertar el número de jugadores: ")


jugadores = int(jugadores)
nombres=[]
saldo=[]



for i in range(jugadores):
    nombre=input(f"Nombre del jugador {i+1}: ")
    nombres.append(nombre)
    saldo.append(500)


print("\t ***JUGADORES REGISTRADOS***")


for i in range(jugadores):
    print(f"{nombres[i]} : {saldo[i]}€")


print("\t QUE COMIENCE LA PARTIDA!")


fichas = ["Coche", "Sombrero", "Perro", "Barco"]
fichas_asignadas = []


for i in range(jugadores):
    numero_ficha = random.randint(0, len(fichas) - 1)
    ficha = fichas.pop(numero_ficha)
    fichas_asignadas.append(ficha)


for i in range(jugadores):
    print(f"{nombres[i]} ({fichas_asignadas[i]}) : {saldo[i]}€")




posiciones= [1]*jugadores
turnos_perdidos = [0] * jugadores
propietario = [None] * 21

casillas = [
    None,
    Casilla("INICIO"),
    Casilla("MADRID"),
    Casilla("PARÍS"),
    Casilla("IMPUESTOS"),
    Casilla("CÁRCEL"),
    Casilla("PANELES SOLARES"),
    Casilla("WELLINGTON"),
    Casilla("CAMBERRA"),
    Casilla("IMPUESTOS"),
    Casilla("PRETORIA"),
    Casilla("ROBO"),
    Casilla("WASHINGTON DC"),
    Casilla("AEROGENERADORES"),
    Casilla("OTTAWA"),
    Casilla("BLOEMFONTEIN"),
    Casilla("RETROCEDE"),
    Casilla("BANCO"),
    Casilla("TOKYO"),
    Casilla("PEKÍN"),
    Casilla("SALIDA")
]


for i in range(jugadores):
    print(f"{nombres[i]} está en la casilla {posiciones[i]}")


rondas=0

while True:


    for i in range(jugadores):


        if saldo[i] <= 0:
            continue

        if turnos_perdidos[i] > 0:
            print(f"\n{nombres[i]} está en la cárcel y pierde el turno.")
            turnos_perdidos[i] -= 1
            continue


        input(f"\nTurno de {nombres[i]}. Pulsa ENTER para tirar el dado...")

        limpiar()

        print(f"Turno de {nombres[i]}")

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
            print(casillas[1].nombre)


        # CASILLA 2
        elif posiciones[i] == 2:
            print(casillas[2].nombre)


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
            print(casillas[3].nombre)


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
            print(casillas[4].nombre)
            print("Toca pagar 75€")
            saldo[i] -= 75


        # CASILLA 5
        elif posiciones[i] == 5:
            print(casillas[5].nombre)
            turnos_perdidos[i] = 1
            print("Pierdes el próximo turno")


        # CASILLA 6
        elif posiciones[i] == 6:
            print(casillas[6].nombre)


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
            print(casillas[7].nombre)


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
            print(casillas[8].nombre)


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
            print(casillas[9].nombre)
            print("Toca pagar 100€")
            saldo[i] -= 100


        # CASILLA 10
        elif posiciones[i] == 10:
            print(casillas[10].nombre)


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


        # CASILLA 11
        elif posiciones[i] == 11:
            print(casillas[11].nombre)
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
            print(casillas[12].nombre)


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
            print(casillas[13].nombre)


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
            print(casillas[14].nombre)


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
            print(casillas[15].nombre)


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
            print(casillas[16].nombre)


            dado_retroceso = random.randint(1, 6)


            print("Tiras el dado para retroceder. Ha salido:")
            tirar_dado(dado_retroceso)


            posiciones[i] -= dado_retroceso


            if posiciones[i] < 1:
                posiciones[i] += 20


            print(f"{nombres[i]} retrocede {dado_retroceso} casillas hasta la casilla {posiciones[i]}")


        # CASILLA 17
        elif posiciones[i] == 17:
            print(casillas[17].nombre)
            print("Recibes 50€ por un ingreso inesperado")
            saldo[i] += 50


        # CASILLA 18
        elif posiciones[i] == 18:
            print(casillas[18].nombre)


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
            print(casillas[19].nombre)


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
            print(casillas[20].nombre)
            saldo[i] += 100
            print(f"{nombres[i]} recibe 100€ por llegar a la salida")


        print(f"Saldo actual: {saldo[i]}€")

        if saldo[i] <= 0:
            print(f"{nombres[i]} ha quebrado y ha sido eliminado.")

            for casilla in range(len(propietario)):
                if propietario[casilla] == i:
                    propietario[casilla] = None
    
    rondas += 1

    if rondas == 20:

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
