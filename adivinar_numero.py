import random

secreto = random.randint(1, 100)

while True:
    intento = int(input("Adivina el número (1-100): "))

    if intento < secreto:
        print("Más alto")
    elif intento > secreto:
        print("Más bajo")
    else:
        print("¡Correcto!")
        break