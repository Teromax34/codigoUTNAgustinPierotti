"""
Ejercicio 10
La serie numérica de Fibonacci declara que cada término de la misma es la suma de los
dos términos anteriores. Teniendo como datos el término N1 y el posterior N2, calcular
y mostrar los 5 términos siguientes.
"""
#defino el array de N1 + N2 + otra variable que permite reasignar los valores a N1 y N2
num = ["","",0]

#ingresamos N1 y N2
i = 0
while i < 2:
    print("ingrese N", (i+1),": ", end="")
    num[i] = input()
    num[i] = int(num[i])
    i += 1

#asignamos a num[2] la suma de n1 y n2, lo imprimimos y despues reasignamos las variables
i = 0
while i < 5:
    num[2] = (num[0] + num[1])
    print(num[0], "+", num[1],"=", num[2])
    num[0] = num[1]
    num[1] = num[2]
    i += 1
