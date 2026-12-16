import random
lista1 = []
lista2 = []

for i in range(20):
    lista1.append(random.randint(0, 50))
    lista2.append(random.randint(0, 50))

interseccao = []

for numero in lista1:
    if numero in lista2 and numero not in interseccao:
        interseccao.append(numero)

interseccao.sort()

print("Lista 1:", lista1)
print("Lista 2:", lista2)
print("Interseccao:", interseccao)

print("Contagem:")

for numero in interseccao:
    quantidade1 = lista1.count(numero)
    quantidade2 = lista2.count(numero)

    print(numero, ": (lista1=", quantidade1, ", lista2=", quantidade2, ")")
