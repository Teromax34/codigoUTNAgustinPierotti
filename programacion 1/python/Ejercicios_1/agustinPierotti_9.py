"""
Ejercicio 9
Tres personas deciden invertir su dinero para formar una empresa. Cada una de ellas
invierte una cantidad distinta. Calcular y mostrar el porcentaje que cada una invierte con
respecto al total de la inversión.
"""
#defino el array de las inversiones
inver = ["","",""]

#ingresamos inversiones
i = 0
while i < 3:
    print("ingrese inversion ", (i+1),": ", end="")
    inver[i] = input()
    i += 1

#sumar todo para obtener total
i = 0
invTotal = 0
while i < 3:
    invTotal = int(inver[i])
    i += 1

print("\ntotal invertido: ", invTotal,"\n")

#defino el array de porcentajes
porc = ["","",""]

#calcular porcentajes ((inversion/totalInvertido)*100) + redondeo
i = 0
while i < 3:
    porc[i] = round((int(inver[i])/invTotal)*100)
    print("inversionista ",(i+1),":",porc[i],"%")
    i += 1


