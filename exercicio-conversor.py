# Função celsius_para_fahrenheit: converte uma temperatura de graus Celsius (°C) para Fahrenheit (°F).
def celsius_para_fahrenheit(c):
    return (c * 9 / 5) + 32


# Função km_para_milhas: converte uma distância de quilómetros (km) para milhas terrestres.
def km_para_milhas(km):
    return km * 0.621371


# Função kg_para_libras: converte uma massa de quilogramas (kg) para libras (lb).
def kg_para_libras(kg):
    return kg * 2.20462

# Função mostrar_menu: exibe o menu de opções 
def mostrar_menu():
    print("\n=== CONVERSOR DE UNIDADES ===")
    print("1 - Celsius para Fahrenheit")
    print("2 - Quilómetros para Milhas")
    print("3 - Quilogramas para Libras")
    print("0 - Sair")

# Loop principal do programa
while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "0":
        print("Saindo do programa...")
        break
    elif opcao == "1":
        celsius = float(input("Digite a temperatura em Celsius: "))
        fahrenheit = celsius_para_fahrenheit(celsius)
        print(f"{celsius}°C é igual a {fahrenheit}°F")
    elif opcao == "2":
        km = float(input("Digite a distância em Quilómetros: "))
        milhas = km_para_milhas(km)
        print(f"{km} km é igual a {milhas} milhas")
    elif opcao == "3":
        kg = float(input("Digite a massa em Quilogramas: "))
        libras = kg_para_libras(kg)
        print(f"{kg} kg é igual a {libras} lb")
    else:
        print("Opção inválida. Tente novamente.")

        