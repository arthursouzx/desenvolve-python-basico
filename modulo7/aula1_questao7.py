import random

def encrypt(nomes):
    chave = random.randint(1, 10)

    nomes_cript = []

    for nome in nomes:
        nome_cript = ""

        for letra in nome:
            codigo = ord(letra) + chave

            if codigo > 126:
                codigo = 33 + (codigo - 127)

            nome_cript += chr(codigo)

        nomes_cript.append(nome_cript)

    return nomes_cript, chave


nomes = ["Luana", "Ju", "Davi", "Vivi", "Pri", "Luiz"]

nomes_cript, chave_aleatoria = encrypt(nomes)

print("Chave de criptografia:", chave_aleatoria)
print("Nomes criptografados:", nomes_cript)