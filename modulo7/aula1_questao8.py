cpf = input("Digite o CPF (XXX.XXX.XXX-XX): ")

cpf = cpf.replace(".", "").replace("-", "")

if len(cpf) != 11 or not cpf.isdigit() or cpf == cpf[0] * 11:
    print("Inválido")

else:
    numeros = [int(numero) for numero in cpf]

    # Calcular o primeiro dígito
    soma = 0

    for i in range(9):
        soma += numeros[i] * (10 - i)

    resto = soma % 11

    if resto < 2:
        digito1 = 0
    else:
        digito1 = 11 - resto

    # Calcular o segundo dígito
    soma = 0

    for i in range(10):
        soma += numeros[i] * (11 - i)

    resto = soma % 11

    if resto < 2:
        digito2 = 0
    else:
        digito2 = 11 - resto

    # Verificar os dígitos
    if digito1 == numeros[9] and digito2 == numeros[10]:
        print("Válido")
    else:
        print("Inválido")