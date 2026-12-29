def validador_senha(senha):

    if len(senha) < 8:
        return False

    maiuscula = False
    minuscula = False
    numero = False
    especial = False

    for letra in senha:
        if letra.isupper():
            maiuscula = True

        elif letra.islower():
            minuscula = True

        elif letra.isdigit():
            numero = True

        else:
            especial = True

    if maiuscula and minuscula and numero and especial:
        return True
    else:
        return False


senha1 = "Senha123@"
senha2 = "senhafraca"
senha3 = "Senha_fraca"

print(validador_senha(senha1))
print(validador_senha(senha2))
print(validador_senha(senha3))