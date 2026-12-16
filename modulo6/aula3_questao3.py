import random

lista = []

for i in range(20):
    numero = random.randint(-10, 10)
    lista.append(numero)

print("Original:", lista)

maior_quantidade = 0
inicio = 0
fim = 0

for i in range(len(lista)):
    quantidade = 0

    for j in range(i, len(lista)):
        if lista[j] < 0:
            quantidade += 1
        else:
            break

        if quantidade > maior_quantidade:
            maior_quantidade = quantidade
            inicio = i
            fim = j

del lista[inicio:fim + 1]

print("Editada:", lista)
