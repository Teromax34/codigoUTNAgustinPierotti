#Ejercicio 2
#Dados cuatro números naturales A, B, C y D, escriba un algoritmo que muestre el promedio obtenido

#Entran los numeros como string
strA = input("ingrese número A: ")
strB = input("ingrese número B: ")
strC = input("ingrese número C: ")
strD = input("ingrese número D: ")

#Se convierten a interger (numero entero)
numA = int(strA)
numB = int(strB)
numC = int(strC)
numD = int(strD)

#Se promedian (sumar todas las variables / cantidad de variables)
promedio = ((numA + numB + numC + numD)/4)

#Se muestra el promedio
print("el promedio de los numeros es: ", promedio)