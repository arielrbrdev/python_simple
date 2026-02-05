horas_trabalhadas = float(input("Digite o número de horas trabalhadas no mês: "))

horas = int(horas_trabalhadas)
minutos = int((horas_trabalhadas - horas) * 60)

print(f"Você trabalhou {horas} horas e {minutos} minutos no mês.")