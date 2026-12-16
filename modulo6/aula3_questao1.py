lista = []

while True:
    numero = input("Digite um número inteiro (ou aperte Enter para terminar): ")

    if numero == "":
        if len(lista) >= 4:
            break
        else:
            print("Digite pelo menos 4 números!")
    else:
        lista.append(int(numero))

print("Lista original:", lista)
print("3 primeiros elementos:", lista[:3])
print("2 últimos elementos:", lista[-2:])
print("Lista invertida:", lista[::-1])
print("Índices pares:", lista[::2])
print("Índices ímpares:", lista[1::2])
