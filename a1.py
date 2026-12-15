from datetime import datetime

nome = input("Digite seu nome: ")

def saudacao():
    hora_atual = datetime.now().hour

    if 5 <= hora_atual < 12:
        return "Bom dia!"
    elif 12 <= hora_atual < 18:
        return "Boa tarde!"
    else:
        return "Boa noite!"

print(f"{saudacao()}, {nome}! São {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")