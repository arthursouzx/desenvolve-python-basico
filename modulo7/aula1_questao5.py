frase = input("Digite uma frase: ")

vogais = "aeiou"
indices = []

for i in range(len(frase)):
    if frase[i].lower() in vogais:
        indices.append(i)

print(len(indices), "vogais")
print("Índices:", indices)