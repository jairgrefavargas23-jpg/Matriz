# Crear matriz vacía 5x5
matriz = [[0 for _ in range(5)] for _ in range(5)]

print("La matriz 5x5:\n")

# Llenar la matriz con valores ingresados por el usuario
for i in range(5):
    for j in range(5):
        matriz[i][j] = int(input(f"Ingrese el valor para la posición [{i}][{j}]: "))

print("\nMatriz ingresada:\n")

# Imprimir la matriz
for i in range(5):
    for j in range(5):
        print(matriz[i][j], end="\t")
    print()