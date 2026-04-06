"""
Ejercicio 6
Se tiene como datos los sueldos de tres empleados: Suel1, Suel2, Suel3 y tres descuentos
variables expresados como porcentajes: Porc1, Porc2, Porc3, respectivamente. Calcular
y mostrar cada uno de los sueldos netos.
"""

#ingresamos los sueldos
print("ingrese sueldos")
strSuel1 = input("ingrese sueldo 1: ")
strSuel2 = input("ingrese sueldo 2: ")
strSuel3 = input("ingrese sueldo 3: ")

#transformamos de str a int
numSuel1 = int(strSuel1)
numSuel2 = int(strSuel2)
numSuel3 = int(strSuel3)

#ingresamos los porcentaje
print("ingrese porcentajes")
strPorc1 = input("ingrese porcentaje 1: ")
strPorc2 = input("ingrese porcentaje 2: ")
strPorc3 = input("ingrese porcentaje 3: ")

#transformamos de str a int
numPorc1 = int(strPorc1)
numPorc2 = int(strPorc2)
numPorc3 = int(strPorc3)

#calculamos el sueldo neto (Sueldo ingresado - ((Porcentaje ingresado / 100) * Sueldo ingresado))
suelNeto1 = ( numSuel1 - ( (numPorc1 / 100) * numSuel1) )
suelNeto2 = ( numSuel2 - ( (numPorc2 / 100) * numSuel2) )
suelNeto3 = ( numSuel3 - ( (numPorc3 / 100) * numSuel3) )

print("Sueldo neto 1: ", suelNeto1)
print("Sueldo neto 2: ", suelNeto2)
print("Sueldo neto 3: ", suelNeto3)