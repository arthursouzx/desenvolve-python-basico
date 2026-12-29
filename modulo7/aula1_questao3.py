import string

while True:
    frase = input('Digite uma frase (digite "fim" para encerrar): ')

    if frase.lower() == "fim":
        break

    frase_limpa = ""

    for letra in frase:
        if letra not in string.punctuation and letra != " ":
            frase_limpa += letra.lower()

    if frase_limpa == frase_limpa[::-1]:
        print('"' + frase + '" é palíndromo')
    else:
        print('"' + frase + '" não é palíndromo')