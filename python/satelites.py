#Um satélite coleta dados sobre a temperatura de uma região em três horários
#distintos do dia. Escreva um programa em Python que receba três valores de
#temperatura (em graus Celsius), calcule a média aritmética das temperaturas

#e:

#- Verifique se a média está acima de 40°C ou se alguma das temperaturas
#individuais ultrapassou 50°C.
#- Calcule a diferença entre a maior e a menor temperatura.
#Mostre no final:

#- A média das temperaturas.
#- A diferença entre a maior e a menor.
#- Um aviso (True/False) indicando se há risco de superaquecimento, de
#acordo com a regra do item 1.
#Dica: use max(), min() e operadores lógicos.

# Entrada de temperaturas
temp1 = float(input("Informe a temperatura 1 (°C): "))
temp2 = float(input("Informe a temperatura 2 (°C): "))
temp3 = float(input("Informe a temperatura 3 (°C): "))
# Cálculo da média
media = (temp1 + temp2 + temp3) / 3
# Verificar risco de superaquecimento
risco_superaquecimento = media > 40 or temp1 > 50 or temp2 > 50 or temp3 > 50
# Calcular a diferença entre a maior e a menor temperatura
diferenca = max(temp1, temp2, temp3) - min  (temp1, temp2, temp3)
# Exibir os resultados
print(f"Média das temperaturas: {media:.2f} °C")
print(f"Diferença entre a maior e a menor temperatura: {diferenca:.2f} °C")
print(f"Risco de superaquecimento: {risco_superaquecimento}")   
