segundos_totais = int(input("Digite o valor em segundos: "))
segundos_restantes = segundos_totais % 3600
horas = segundos_totais // 3600
minutos = segundos_restantes // 60

print(f"Resultado: {horas} hora(s), {minutos} minuto(s) e {segundos_restantes} segundo(s)")