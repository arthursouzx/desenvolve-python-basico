data = input("Digite uma data de nascimento: ")

dia, mes, ano = data.split("/")

meses = [
    "Janeiro", "Fevereiro", "Março", "Abril",
    "Maio", "Junho", "Julho", "Agosto",
    "Setembro", "Outubro", "Novembro", "Dezembro"
]

mes_extenso = meses[int(mes) - 1]

print("Você nasceu em", dia, "de", mes_extenso, "de", ano + ".")