"""
Ejercicio 8
Dado un número natural N, se quiere obtener un número real R que sea el resultado de
dividir la suma de los dígitos de N por la cantidad de dígitos que posee N. Por ejemplo:
Si N = 3421 luego R = 10/4 = 2.5
"""

#ingresamos el numero N
inputNum = input("ingrese número: ")

#un ciclo while que por cada digito del numero ingresado sume el numero de indice i a sumDgt
sumDgt = 0
i = 0
while i < len(inputNum):
    sumDgt = sumDgt + int(inputNum[i])
    i += 1

print("todos los digitos sumados entre si: ", sumDgt)
print("digitos en el numero: ", len(inputNum))

#calculamos el numero final
numFinal = (sumDgt / len(inputNum))
print("el numero ingresado pasado por formula rara: ", numFinal)