def contar_vogais(p):
    cont = 0
    for letra in p.lower():
        if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u":
            cont += 1
    return cont




palavra = "escola"
total_vogais = contar_vogais(palavra)
print(f'Existem no total {total_vogais} vogais em "{palavra}".')