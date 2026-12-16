frase = input("Digite uma frase: ")

vogais = [letra for letra in frase if letra.lower() in "aeiou"]
vogais.sort()

consoantes = [letra for letra in frase if letra.lower() not in "aeiou" and letra.isalpha()]

print("Vogais:", vogais)
print("Consoantes:", consoantes)
