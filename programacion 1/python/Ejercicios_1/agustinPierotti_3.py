#Ejercicio 3
#Sean N y M dos números naturales, escriba un algoritmo para determinar si N es divisible por M

#Se ingresan los numeros
print("ingrese 2 numeros naturales")
strN = input("Numero 1: ")
strM = input("Numero 2: ")

#Se convierten a int
numN = int(strN)
numM = int(strM)

#Le asignamos el mod de N y M a una variable
checkNM = numN % numM

#Si el modulo de N y M es cualquier otra cosa que 0, no son divisibles
if checkNM == 0:
    print("los numeros son divisibles")
else:
    print("los numeros NO son divisibles")

