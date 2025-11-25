#Juego de numeros de adivinanza

import random #sirve para generar numeros aleatorios
import time #sirve para manejar el tiempo

# variable para crear un numero aleatorio entre (1 y 10)   
numero_aleatorio = random.randint(1, 10)

intentos = 0 # contador de intentos
print ("¡Bienvenido al juego de adivinanza de números!")
time.sleep(1) #pausa de 1 segundo
print ("Estoy pensando en un número entre 1 y 10.")
time.sleep(1) #pausa de 1 segundo

# Bucle principal del juego
adivinado = False
while not adivinado:
    try:
        numero_usuario = int(input("\n¿Qué número estoy pensando? Ingresa tu respuesta: "))
        
        # Validar que el número esté en rango
        if numero_usuario < 1 or numero_usuario > 10:
            print("Por favor, ingresa un número entre 1 y 10.")
            continue
        
        intentos += 1
        
        # Comparar el número del usuario con el aleatorio
        if numero_usuario == numero_aleatorio:
            print(f"\n¡Felicidades! ¡Adivinaste el número {numero_aleatorio}!")
            print(f"Lo hiciste en {intentos} intento(s).")
            adivinado = True
        elif numero_usuario < numero_aleatorio:
            print("El número que estoy pensando es MÁS GRANDE. Intenta de nuevo.")
        else:
            print("El número que estoy pensando es MÁS PEQUEÑO. Intenta de nuevo.")
    
    except ValueError:
        print("Error: Por favor, ingresa un número válido.")

print("\n¡Gracias por jugar!")
time.sleep(1)