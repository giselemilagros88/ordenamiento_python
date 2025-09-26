"""
SELECTION SORT DESCENDENTE

Descripción:
Selecciona el valor máximo de la lista y lo coloca al inicio.
Ordena la lista de mayor a menor.

Ventajas:
- Simple y fácil de implementar.
Desventajas:
- Ineficiente para listas grandes (O(n²)).
"""

# Lista a ordenar
lista = [64, 25, 12, 22, 11]

# Recorremos toda la lista excepto el último elemento
i = 0
while i < len(lista) - 1:
    max_idx = i  # Suponemos que el máximo está en la posición actual
    j = i + 1
    while j < len(lista):
        if lista[j] > lista[max_idx]:  # Buscamos el valor más grande
            max_idx = j
        j = j + 1
    # Intercambiamos el máximo encontrado con el elemento en la posición i
    temp = lista[i]
    lista[i] = lista[max_idx]
    lista[max_idx] = temp
    i = i + 1

# Mostramos la lista ordenada de mayor a menor
print("Lista ordenada de mayor a menor con Selection Sort:", lista)
