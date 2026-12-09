# Biblioteca del proyecto

import os

class Casilla:
    def __init__(self, nombre):
        self.nombre = nombre

def limpiar():
    os.system("cls")

def tirar_dado(numero):
    if numero == 1:
        print("┌─────┐")
        print("│     │")
        print("│  ●  │")
        print("│     │")
        print("└─────┘")

    elif numero == 2:
        print("┌─────┐")
        print("│●    │")
        print("│     │")
        print("│    ●│")
        print("└─────┘")

    elif numero == 3:
        print("┌─────┐")
        print("│●    │")
        print("│  ●  │")
        print("│    ●│")
        print("└─────┘")

    elif numero == 4:
        print("┌─────┐")
        print("│●   ●│")
        print("│     │")
        print("│●   ●│")
        print("└─────┘")

    elif numero == 5:
        print("┌─────┐")
        print("│●   ●│")
        print("│  ●  │")
        print("│●   ●│")
        print("└─────┘")

    elif numero == 6:
        print("┌─────┐")
        print("│●   ●│")
        print("│●   ●│")
        print("│●   ●│")
        print("└─────┘")
