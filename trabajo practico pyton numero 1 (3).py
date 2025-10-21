# integrentes: Grupo 5 alejo mayorga, Dario minagali, Nicolas del cuetera, Tomas de leeuw, Matias Di Donato


import random

# Generar número aleatorio entre 1 y 50
numero_secreto = random.randint(1, 50)

# Variables iniciales
intentos = 0
max_intentos = 5
acertado = False

print("🎯 Bienvenido al juego de adivinar el número!")
print("Tienes 5 intentos para adivinar un número entre 1 y 50.")

# Bucle principal
while intentos < max_intentos and not acertado:
    # Solicitar número al jugador
    intento = int(input(f"\nIntento {intentos + 1}: Ingresa tu número → "))
# Aumento de intentos (operador de asignación +=)
    intentos += 1

    # Condicionales para verificar el intento
    if intento == numero_secreto:
        print("🎉 ¡Felicitaciones! Adivinaste el número secreto.")
        acertado = True
    elif intento < numero_secreto:
        print("❌ Incorrecto. El número secreto es mayor.")
    else:
        print("❌ Incorrecto. El número secreto es menor.")

# Verificar si perdió
if not acertado:
    print(f"\n😢 Se acabaron tus intentos. El número secreto era {numero_secreto}.")