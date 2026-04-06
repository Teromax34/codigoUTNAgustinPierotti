"""
Ejercicio 7
Dados dos nombres escritos en minúscula obtengo la longitud de cada uno de ellos.
Detallar tipo de datos de la entrada y de la salida.
"""

#ingresamos los strings
print("ingrese strings")
str1 = input("ingrese string 1: ")
str2 = input("ingrese string 2: ")

#sacamos la longitud del string en minuscula (usando el .lower)
long1 = (len(str1.lower()))
long2 = (len(str2.lower()))

#imprimir datos
print("==entradas==")

print("el string 1 es de tipo:", type(str1))
print("el string 2 es de tipo:", type(str2))


print("\n==salidas==")

print("longitud de string 1:", long1)
print("longitud de string 2:", long2, "\n")

print("tipo de dato de longitud 1:", type(long1))
print("tipo de dato de longitud 2:", type(long2))