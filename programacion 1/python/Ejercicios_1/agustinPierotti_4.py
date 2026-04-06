#Ejercicio 4
#Se necesita obtener el promedio simple de un estudiante a partir de sus 3 notas parciales

#ingresamos los numeros
print("ingrese sus notas porque \nesto es una actividad distinta de la 2")
strA = input("ingrese número A: ")
strB = input("ingrese número B: ")
strC = input("ingrese número C: ")

#transformamos de str a int
numA = int(strA)
numB = int(strB)
numC = int(strC)

#le damos el promedio a una variable
promedio = ((numA + numB + numC)/3)

#mostramos
print("el promedio de sus notas es: ", promedio)