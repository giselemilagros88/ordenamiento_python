'''
Explicación didáctica del algoritmo
Lista plana: pasamos todos los valores a una lista común.

Burbuja: comparamos cada par de elementos y los reordenamos.

Reconstrucción: insertamos los valores ordenados de nuevo en la matriz.'''

# Creamos una matriz 3x3 con valores desordenados
matriz = [
    [9, 2, 7],
    [4, 6, 1],
    [8, 3, 5]
]

# Mostramos la matriz original
print("Matriz original:")
i = 0
while i < 3:
    print(matriz[i])
    i = i + 1

# Paso 1: convertir la matriz en una lista (lista plana)
lista = []  # Creamos una nueva lista vacía
i = 0
while i < 3:
    j = 0
    while j < 3:
        lista.append(matriz[i][j])  # Agregamos cada elemento a la lista
        j = j + 1
    i = i + 1

# Paso 2: ordenamos la lista usando el algoritmo burbuja
n = len(lista)  # Cantidad de elementos (9)
i = 0
while i < n - 1:  # Repetimos el proceso de burbujeo
    j = 0
    while j < n - 1 - i:
        if lista[j] > lista[j + 1]:
            # Intercambiamos los valores si están en mal orden
            aux = lista[j]
            lista[j] = lista[j + 1]
            lista[j + 1] = aux
        j = j + 1
    i = i + 1

# Paso 3: volver a cargar la matriz con los valores ordenados
k = 0  # Usamos una variable para recorrer la lista ordenada
i = 0
while i < 3:
    j = 0
    while j < 3:
        matriz[i][j] = lista[k]  # Reemplazamos el valor original por el ordenado
        k = k + 1
        j = j + 1
    i = i + 1

# Mostramos la matriz ya ordenada
print("Matriz ordenada:")
i = 0
while i < 3:
    print(matriz[i])
    i = i + 1
