"""
BUBBLE SORT DESCENDENTE

Descripción:
Compara elementos adyacentes e intercambia si están en el orden incorrecto.
Ordena de mayor a menor.

Ventajas:
- Simple de implementar.
Desventajas:
- Muy ineficiente para listas grandes (O(n²)).
"""

lista = [64, 34, 25, 12, 22, 11, 90]

n = len(lista)
i = 0
while i < n - 1:
    intercambiado = False
    j = 0
    while j < n - 1 - i:
        if lista[j] < lista[j + 1]:  # CAMBIO: buscamos el mayor primero
            # Intercambio
            temp = lista[j]
            lista[j] = lista[j + 1]
            lista[j + 1] = temp
            intercambiado = True
        j = j + 1
    if not intercambiado:  # Si no hubo ningún intercambio, la lista ya está ordenada
        break
    i = i + 1

print("Lista ordenada de mayor a menor con Bubble Sort:", lista)
