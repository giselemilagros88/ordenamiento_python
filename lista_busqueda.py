'''
Explicación del algoritmo de búsqueda secuencial

Recorre la lista desde el principio hasta el final.

Compara cada elemento con el valor buscado.

Si lo encuentra, guarda la posición y termina.

Si no lo encuentra, recorre toda la lista.

Ventajas:

Simple de programar.

Funciona con listas desordenadas.

Desventajas:

Lento en listas grandes (complejidad O(n)).
'''



# Inicializamos la lista vacía
lista = []

# Vamos a cargar 5 números en la lista usando un bucle while
i = 0
while i < 5:
    # Solicitamos al usuario un número y lo convertimos a entero
    numero = int(input("Ingrese un número: "))
    
    # Agregamos ese número a la lista con append
    lista.append(numero)
    
    # Aumentamos el contador
    i = i + 1

# Mostramos la lista cargada
print("Lista cargada:", lista)

# Ahora pedimos un número a buscar
valor_buscado = int(input("Ingrese el valor que desea buscar: "))

# Inicializamos una variable para guardar la posición si se encuentra
posicion = -1  # -1 indica que aún no se encontró

# Usamos otro while para recorrer la lista
i = 0
while i < len(lista):
    # Comparamos el valor actual de la lista con el valor buscado
    if lista[i] == valor_buscado:
        posicion = i  # Guardamos la posición donde lo encontramos
        break         # Salimos del bucle porque ya lo encontramos
    i = i + 1

# Mostramos el resultado
if posicion == -1:
    print("El valor no se encuentra en la lista.")
else:
    print("El valor se encuentra en la posición:", posicion)
