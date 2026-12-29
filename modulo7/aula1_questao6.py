frase = input("Digite uma frase: ")
palavra = input("Digite a palavra objetivo: ")

palavras = frase.split()

anagramas = []

for p in palavras:
    if sorted(p.lower()) == sorted(palavra.lower()):
        anagramas.append(p)

print("Anagramas:", anagramas)