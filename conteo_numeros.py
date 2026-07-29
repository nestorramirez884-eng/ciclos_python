mayores = 0
menores = 0
ceros = 0

cantidad = int(input("¿Cuántos números ingresarás? "))

for i in range(cantidad):
    numero = float(input("Número: "))

    if numero > 0:
        mayores += 1
    elif numero < 0:
        menores += 1
    else:
        ceros += 1

print("Positivos:", mayores)
print("Negativos:", menores)
print("Ceros:", ceros)
