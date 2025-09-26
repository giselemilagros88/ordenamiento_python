"""
MERGESORT DESCENDENTE

Descripción:
Divide la lista en mitades, ordena cada una y luego las une de mayor a menor.

Ventajas:
- Muy eficiente y estable.
Desventajas:
- Requiere memoria adicional.
"""

def merge_sort_desc(lista):
    if len(lista) > 1:
        mitad = len(lista) // 2
        izquierda = lista[:mitad]
        derecha = lista[mitad:]

        merge_sort_desc(izquierda)
        merge_sort_desc(derecha)

        i = j = k = 0
        while i < len(izquierda) and j < len(derecha):
            if izquierda[i] >= derecha[j]:  # CAMBIO: >= para ordenar de mayor a menor
                lista[k] = izquierda[i]
                i = i + 1
            else:
                lista[k] = derecha[j]
                j = j + 1
            k = k + 1

        while i < len(izquierda):
            lista[k] = izquierda[i]
            i = i + 1
            k = k + 1

        while j < len(derecha):
            lista[k] = derecha[j]
            j = j + 1
            k = k + 1

lista = [38, 27, 43, 3, 9, 82, 10]
merge_sort_desc(lista)
print("Lista ordenada de mayor a menor con MergeSort:", lista)
