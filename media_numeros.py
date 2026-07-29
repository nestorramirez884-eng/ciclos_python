suma = 0
contador = 0

while True:
    numero = float(input("Número (negativo para terminar): "))

    if numero < 0:
        break

    suma += numero
    contador += 1

if contador > 0:
    print("Media:", suma / contador)
else:
    print("No ingresaste números positivos.")
    