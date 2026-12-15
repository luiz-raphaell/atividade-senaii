def filtrar_pares(lista):
    pares = []
    for num in lista:
        if num % 2 == 0:
            pares.append(num)
    return pares

pares = filtrar_pares([1, 4, 7, 10, 13, 16],)
print(f"Números pares: {pares}")