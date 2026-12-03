# registro_de_jugadores.py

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


for i in range(jugadores):
    print(f"{nombres[i]} está en la casilla {posiciones[i]}")