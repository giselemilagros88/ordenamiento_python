"""
QUICKSORT DESCENDENTE

Descripción:
Ordena de mayor a menor dividiendo la lista en mayores y menores al pivote.

Ventajas:
- Muy eficiente (promedio O(n log n)).
Desventajas:
- Peor caso O(n²), no estable.
"""

def quicksort_desc(lista):
    if len(lista) <= 1:
        return lista
    else:
        pivote = lista[0]  # Tomamos el primer elemento como pivote
        mayores = []  # Elementos mayores que el pivote
        menores = []  # Elementos menores o iguales
        i = 1
        while i < len(lista):
            if lista[i] > pivote:
                mayores.append(lista[i])
            else:
                menores.append(lista[i])
            i = i + 1
        return quicksort_desc(mayores) + [pivote] + quicksort_desc(menores)

lista = [10, 7, 8, 9, 1, 5]
lista_ordenada = quicksort_desc(lista)
print("Lista ordenada de mayor a menor con QuickSort:", lista_ordenada)
