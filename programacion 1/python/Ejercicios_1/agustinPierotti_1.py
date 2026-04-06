#Ejercicio 1
#Dados cuatro números naturales A, B, C y D, escriba un algoritmo que dé la sumatoria.

#Entran los numeros como string
strA = input("ingrese número A: ")
strB = input("ingrese número B: ")
strC = input("ingrese número C: ")
strD = input("ingrese número D: ")

#Se transforman a interger (numero natural)
numA = int(strA)
numB = int(strB)
numC = int(strC)
numD = int(strD)

#Se suman
sumatoria = (numA + numB + numC + numD)

#Se muestran
print("la sumatoria de los numeros es: ", sumatoria)