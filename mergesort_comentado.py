"""
MERGESORT

Descripción:
Algoritmo de ordenamiento que divide la lista en mitades, las ordena recursivamente
y luego las combina ordenadamente.

Ventajas:
- Muy eficiente: O(n log n) en todos los casos.
- Estable: mantiene el orden relativo de elementos iguales.

Desventajas:
- Usa más memoria (requiere listas auxiliares).
- Más complejo de implementar que otros métodos simples.
"""

# Función recursiva de Merge Sort
def merge_sort(lista):
    if len(lista) > 1:  # Solo dividimos si hay más de un elemento
        mitad = len(lista) // 2  # Calculamos el punto medio
        izquierda = lista[:mitad]  # Dividimos la lista en dos mitades
        derecha = lista[mitad:]

        merge_sort(izquierda)  # Ordenamos recursivamente cada mitad
        merge_sort(derecha)

        # Intercalamos las dos mitades ordenadas
        i = j = k = 0
        while i < len(izquierda) and j < len(derecha):
            if izquierda[i] <= derecha[j]:
                lista[k] = izquierda[i]
                i = i + 1
            else:
                lista[k] = derecha[j]
                j = j + 1
            k = k + 1

        # Agregamos los elementos restantes
        while i < len(izquierda):
            lista[k] = izquierda[i]
            i = i + 1
            k = k + 1

        while j < len(derecha):
            lista[k] = derecha[j]
            j = j + 1
            k = k + 1

# Lista a ordenar
lista = [38, 27, 43, 3, 9, 82, 10]
merge_sort(lista)
print("Lista ordenada con MergeSort:", lista)
