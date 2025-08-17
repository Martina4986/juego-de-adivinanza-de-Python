

import random


numero_secreto = random.randint(1,100)
cant_intentos = 0
cant_max_de_intentos = 5
adivinado= False

print ("Bienvenido al juego de adivinar el número secreto")

while not adivinado:
    if not cant_intentos < cant_max_de_intentos:
        print ("Game Over, superaste la cantidad de chances")
        break

    entrada = input("Introduce un número del 1 al 99: ") 
    nuemero = int(entrada)

    if nuemero == numero_secreto:
        print ("Felicidades, has adivinado el número")
        adivinado = True
    elif nuemero < numero_secreto:
        print ("EL número es mayor al ingresado)")
    else:
        print ("el número es menor al ingresado")

    cant_intentos += 1    

