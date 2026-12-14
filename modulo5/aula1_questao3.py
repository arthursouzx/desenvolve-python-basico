import random

numero = random.randint(1, 10)

palpite = int(input("Adivinhe o número entre 1 e 10: "))

while palpite != numero:

    if palpite > numero:
        print("Muito alto, tente novamente!")

    else:
        print("Muito baixo, tente novamente!")

    palpite = int(input("Adivinhe o número entre 1 e 10: "))

print("Correto! O número é", numero)