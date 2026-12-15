def atingir_meta(meta):
  saldo_acumulado = 0.0
  semanas = 0

  while saldo_acumulado < meta:
    semanas += 1
    deposito = float(input(f"Digite o valor depositado na semana {semanas}: "))
    saldo_acumulado += deposito

  return semanas



objetivo = float(input("Qual valor financeiro você deseja juntar? "))
total_semanas = atingir_meta(objetivo)
print(f"Parabéns! Você atingiu a meta em {total_semanas} semana(s).")
