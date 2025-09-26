"""
QUICKSORT

Descripción:
Algoritmo de ordenamiento eficiente que selecciona un pivote y divide la lista en dos sublistas:
una con los elementos menores y otra con los mayores. Ordena recursivamente.

Ventajas:
- Muy rápido en la práctica (O(n log n) promedio).
- Ordenamiento in-place (usa poca memoria).

Desventajas:
- Peor caso O(n^2) si se elige mal el pivote.
- No es estable (puede cambiar el orden relativo de elementos iguales).
"""

# Función recursiva de QuickSort
def quicksort(lista):
    if len(lista) <= 1:  # Caso base: lista vacía o con un solo elemento
        return lista
    else:
        pivote = lista[0]  # Elegimos el primer elemento como pivote
        menores = []  # Sublista de elementos menores al pivote
        mayores = []  # Sublista de elementos mayores o iguales al pivote
        i = 1
        while i < len(lista):
            if lista[i] < pivote:
                menores.append(lista[i])
            else:
                mayores.append(lista[i])
            i = i + 1
        # Recursión: ordenamos las sublistas
        # y combinamos el resultado con el pivote
        # quicksort(menores) + [pivote] + quicksort(mayores)
        return quicksort(menores) + [pivote] + quicksort(mayores)  # Combinamos resultados

# Lista a ordenar
lista = [10, 7, 8, 9, 1, 5]
lista_ordenada = quicksort(lista)
print("Lista ordenada con QuickSort:", lista_ordenada)
