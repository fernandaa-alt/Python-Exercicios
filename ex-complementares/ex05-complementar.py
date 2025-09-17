votos_brancos = int(input("Insira a quantidade de votos brancos: "))
votos_nulos = int(input("Insira a quantidade de votos nulos: "))
votos_validos = int(input("Insira a quantidade de votos válidos: "))

total_votos = votos_brancos + votos_validos + votos_nulos
pct_brancos = (votos_brancos / total_votos) * 100
pct_nulos = (votos_nulos / total_votos) * 100
pct_validos = (votos_validos / total_votos) * 100

print(f"Brancos: {pct_brancos:.2f}% | Nulos: {pct_nulos:.2f}% | Válidos: {pct_validos:.2f}%")