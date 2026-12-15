def avaliar_media(nome, notas):
    media = sum(notas) / 4

    if media >= 6.0:
        situacao = "Aprovado"
    elif media >= 4.0:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"

    return f"{nome}: {situacao}"


resultados_dos_alunos = []
for i in range(3):
    nome = input("Digite o nome do aluno: ")
    notas = []
    for j in range(4):
        nota = float(input(f"Digite a nota {j + 1}: "))
        notas.append(nota)
    resultados_dos_alunos.append(avaliar_media(nome, notas))

for resultado in resultados_dos_alunos:
    print(resultado)
