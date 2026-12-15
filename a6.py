def calcular_frete(valor_total, regiao):
    regiao = regiao.strip().upper()


    if valor_total >= 200.0:
        return 0.0


    if regiao == "SE":
        return 15.0
    elif regiao in ("S", "CO"):
        return 20.0
    elif regiao in ("NE", "N"):
        return 30.0
    else:
        raise ValueError(f'Região inválida: "{regiao}". Use SE, S, CO, NE ou N.')




# Exemplos de teste
print(calcular_frete(250.0, "NE")) 
print(calcular_frete(120.0, "se"))  
print(calcular_frete(80.0, "CO"))   
print(calcular_frete(50.0, "N"))