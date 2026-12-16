import random
lista = []

for i in range(20):
    numero = random.randint(-100, 100)
    lista.append(numero)

print("Lista ordenada:", sorted(lista))
print("Lista original:", lista)

maior = lista.index(max(lista))
menor = lista.index(min(lista))

print("Índice do maior valor:", maior)
print("Índice do menor valor:", menor)
