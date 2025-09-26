'''
Explicación del algoritmo
¿Cómo trabaja la carga secuencial?

Se recorren las filas con i y las columnas con j.

Se arma una fila por iteración y se agrega a la matriz general.

¿Cómo trabaja la búsqueda secuencial en matriz?

Compara uno por uno cada elemento en [i][j].

Si lo encuentra, corta con break.

Si no lo encuentra, recorre toda la matriz.
Simple de implementar.

No necesita que la matriz esté ordenada.

❌ Desventajas
Lenta en matrices grandes: complejidad O(n * m) (n filas, m columnas).
'''

# Inicializamos una lista vacía para la matriz
matriz = []

# Vamos a cargar 3 filas
i = 0 #inicializador
while i < 3: #condicional para que entre al bucle
    fila = []  # Creamos una fila vacía
    j = 0
    while j < 3:  # Para cada fila, cargamos 3 columnas
        # Pedimos un número para la posición actual
        valor = int(input("Ingrese un número para [" + str(i) + "][" + str(j) + "]: "))
        fila.append(valor)  # Lo agregamos a la fila
        j = j + 1
    matriz.append(fila)  # Terminada la fila, la agregamos a la matriz
    i = i + 1 # Aumentamos el contador de filas

# Mostramos la matriz cargada
print("Matriz ingresada:")
i = 0
while i < 3:
    print(matriz[i])
    i = i + 1

# Búsqueda secuencial en la matriz
numero = int(input("Ingrese un número a buscar: "))
encontrado = False  # Variable para saber si se encontró

i = 0
while i < 3:
    j = 0
    while j < 3:
        if matriz[i][j] == numero:
            print("Número encontrado en posición [" + str(i) + "][" + str(j) + "]")
            encontrado = True
            break
        j = j + 1
    if encontrado:
        break
    i = i + 1

if not encontrado:
    print("El número no se encuentra en la matriz.")
