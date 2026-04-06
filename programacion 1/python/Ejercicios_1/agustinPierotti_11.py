"""
Ejercicio 11
Ingresar un número entero N, calcular y mostrar la sumatoria de los 5 enteros
posteriores a N.
"""

#ingresamos N y lo pasamos a int
numInicial = input("ingrese un numero:")
numInicial = int(numInicial)

# muestra los numeros consecutivos y calcula la sumatoria
i = 0
sumatoria = 0
while i < 5:
    if i < 4:
        print((numInicial+i+1),"+ ", end="")
        sumatoria = (sumatoria + (numInicial + i + 1))
        i += 1
    else:
        print((numInicial+i+1),"", end="")
        sumatoria = (sumatoria + (numInicial + i + 1))
        i += 1

print("=", sumatoria)