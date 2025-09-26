'''
Explicación del algoritmo burbuja
Se llama así porque los números grandes “suben” como burbujas al final.

En cada pasada compara elementos vecinos.

Si están en mal orden, los intercambia.

Al final de cada pasada, el elemento más grande se coloca en su lugar.

Ventajas:

Fácil de entender y enseñar.

Desventajas:

Muy ineficiente en listas grandes (complejidad O(n²)).

Solo útil para listas pequeñas o por aprendizaje.

'''


# Lista original de números desordenados
lista = [4, 3, 2, 1] # objetivo --->[1, 2, 3, 4]

# Mostramos la lista original
print("Lista original:", lista)

# Guardamos el tamaño de la lista
cant_elementos = len(lista)
print("Tamaño de la lista:", cant_elementos)

# Primer bucle: cantidad de pasadas
posicion_i = 0
# si la lista tiene 4 elementos, se necesitan 4 pasadas
# para que el último elemento quede en su lugar
# el while se ejecuta 4 veces porque va a ir de 0 a 3
while posicion_i < cant_elementos - 1:
    # Segundo bucle: comparar pares de elementos vecinos
    comparador = 0
    # empieza en 0 y si tiene 4 elementos
    # segundo while =  
    # 1re vuelta=  0 <  (3)
    # 2da vuelta= 1 <  (3)
    # 3ra vuelta= 2 <  (3)
    while comparador < cant_elementos - 1 - posicion_i:
        # Si el elemento actual es mayor al siguiente, los intercambiamos
        valor_posicion_actual = lista[comparador]
        valor_posicion_siguiente = lista[comparador + 1]
        if valor_posicion_actual > valor_posicion_siguiente:
            valor_mayor = lista[comparador]            # Guardamos el valor temporalmente
            lista[comparador] = lista[comparador + 1]   # Intercambiamos
            lista[comparador + 1] = valor_mayor
        comparador = comparador + 1
    # Al final de cada pasada, el elemento más grande se coloca en su lugar
        print("valor de i:", posicion_i)
        print("valor de j:", comparador)
        print(lista) 
    posicion_i = posicion_i + 1

# Mostramos la lista ordenada
print("Lista ordenada:", lista)
'''''' 
