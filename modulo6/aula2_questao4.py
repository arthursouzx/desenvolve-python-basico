lista1 = []
lista2 = []
lista3 = []

quantidade1 = int(input("Digite a quantidade de elementos da lista 1: "))

print("Digite os", quantidade1, "elementos da lista 1:")

for i in range(quantidade1):
    numero = int(input())
    lista1.append(numero)

quantidade2 = int(input("Digite a quantidade de elementos da lista 2: "))

print("Digite os", quantidade2, "elementos da lista 2:")

for i in range(quantidade2):
    numero = int(input())
    lista2.append(numero)

for i in range(min(len(lista1), len(lista2))):
    lista3.append(lista1[i])
    lista3.append(lista2[i])

if len(lista1) > len(lista2):
    for i in range(len(lista2), len(lista1)):
        lista3.append(lista1[i])

else:
    for i in range(len(lista1), len(lista2)):
        lista3.append(lista2[i])

print("Lista intercalada:", *lista3)
