def saudar(nome):
    print(f"Ola, {nome}")

    saudar("ana ")

def estatisticas(nums): #funçoes em python
    total = sum(nums)
    media = total / len(nums)
    return total, media

t,m = estatisticas([8,9,7])
print(f"total: {t}, Média: {m} ")

t1, m1 = estatisticas([1])
print(f"Total: {t1}, Media: {m1} ")

def somar(a, b): return a + b
def subtrair(a, b): return a - b
def multiplicar(a, b): return a * b
def dividir(a, b): 
    if b == 0: return "Error!"
    return a / b

while True:
    op = input("operacão da calculadora (+-*/0) ou 0 para sair:")
    if op == "0": break
    a = float(input("digite o primeiro número: "))
    b = float(input("digite o segundo número: "))

if op == "+":
    print(f"Resultado : {somar(a, b)}")

