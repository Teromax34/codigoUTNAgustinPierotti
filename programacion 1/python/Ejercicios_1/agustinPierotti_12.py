"""
Ejercicio 12
Teniendo como dato un número par N, calcular y mostrar los cinco impares siguientes a
él.
"""

#ingresamos N y si no es par te pregunta devuelta
esNPar = False
while esNPar == False:
    numInicial = input("ingrese un numero par:")
    numInicial = int(numInicial)
    if ((numInicial % 2)== 0):
        esNPar = True
    else:
        print("ese número no es par tonto")


print("Numeros impares que le siguen a", numInicial)

#calcula numeros impares calculando el num inicial + indice hasta que encuentra 5
i = 1
imparesEncontrados = 0
encontre5Impares = False
while encontre5Impares == False:

    #si no encontraste 5 pares, sigue buscando
    if imparesEncontrados < 5:

        #si el NumeroInicial + Indice es impar, sumar 1 impares encontrados y al indice
        #si no, solo sumar el indice
        if (((numInicial + i) % 2) != 0):

            #arreglo visual, si es el ultimo numero impar, no agregar "," al final
            if imparesEncontrados < 4:
                print((numInicial + i),",", end="", sep="")
                imparesEncontrados +=1
                i += 1

            else:
                print((numInicial + i), sep="")
                imparesEncontrados +=1
                i += 1

        else:
            i += 1
            continue

    else:
        encontre5Impares = True
