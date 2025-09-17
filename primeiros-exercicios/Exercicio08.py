nome = str(input("Nome do vendedor: "))
carros = int(input("Quantidade de carros vendidos: "))
totalvendas = float(input("Valor total das vendas: "))
fixo = 2500
comfixa = carros * 200
percentvendas = totalvendas * 0.02
salario = fixo + comfixa + percentvendas
print(f"O vendedor {nome} receberá um salário de R$ {salario}")