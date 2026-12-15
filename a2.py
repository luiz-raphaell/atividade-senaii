def calcula_desconto(valor, cd):
    return print("O valor com desconto é: ",(valor + (valor * cd) / 100))


print("vamos calcular o valor de desconto recebido")
valor = int(input("digite o valor do produto: "))
cd = int(input("digite o desconto: "))
print("calculando desconto")
calcula_desconto(valor,cd)