matriz = [[0 for _ in range(5)] for _ in range(5)]

# 1. Bloque para ingresar los datos
for i in range(5):
    for j in range(5):
        valor = int(input(f"Ingrese el valor numérico para la posición [{i}][{j}]: "))
        matriz[i][j] = valor

# 2. Bloque separado para imprimir la tabla
for i in range(5):
    for j in range(5):
        print(matriz[i][j], end="\t")
    print() # Este print va alineado con el 'for j'