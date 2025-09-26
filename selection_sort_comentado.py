"""
SELECTION SORT

Descripción:
Algoritmo de ordenamiento que selecciona el valor mínimo de la lista y lo coloca
en la primera posición, luego repite el proceso con el resto de la lista.

Ventajas:
- Fácil de entender e implementar.
- No requiere estructura auxiliar (ordenamiento in-place).

Desventajas:
- Poco eficiente en listas grandes (complejidad O(n^2)).
"""

# Lista a ordenar
lista = [64, 25, 12, 22, 11]

# Recorremos toda la lista excepto el último elemento
i = 0
while i < len(lista) - 1:
    min_idx = i  # Suponemos que el mínimo está en la posición actual
    j = i + 1
    while j < len(lista):
        if lista[j] < lista[min_idx]:  # Si encontramos un valor menor
            min_idx = j  # Actualizamos la posición del mínimo
        j = j + 1
    # Intercambiamos el valor mínimo encontrado con el primer valor no ordenado
    temp = lista[i]
    lista[i] = lista[min_idx]
    lista[min_idx] = temp
    i = i + 1

# Mostramos la lista ordenada
print("Lista ordenada con Selection Sort:", lista)
