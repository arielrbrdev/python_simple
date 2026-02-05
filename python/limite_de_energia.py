#Elabore um programa para calcular se uma casa ultrapassou o limite permitido de
#consumo de energia por cômodo. O sistema deve receber como entrada:
#- O número total de cômodos (int)
#- O consumo médio por cômodo em kWh (float)
#- O limite máximo de consumo total permitido (const, 500.0 kWh)
#Com base nas entradas, calcule:
#- O consumo total.
#- Se o consumo total excedeu o limite (retorne True ou False).
#- Se a média por cômodo é maior que 75 kWh e o total ultrapassa o limite.
#Exiba todos os resultados.

# Constante para o limite máximo de consumo total permitido
LIMITE_MAXIMO = 500.0
# Entrada de dados
num_comodos = int(input("Informe o número total de cômodos: "))
consumo_medio = float(input("Informe o consumo médio por cômodo em kWh: "))
# Cálculo do consumo total
consumo_total = num_comodos * consumo_medio
# Verificar se o consumo total excedeu o limite
excedeu_limite = consumo_total > LIMITE_MAXIMO
# Verificar se a média por cômodo é maior que 75 kWh e o total
# ultrapassa o limite
media_maior_75_e_excedeu_limite = consumo_medio > 75 and excedeu_limite
# Exibir os resultados
print(f"Consumo total: {consumo_total:.2f} kWh")
print(f"Excedeu o limite: {excedeu_limite}")
print(f"Média por cômodo > 75 kWh e excedeu o limite: {media_maior_75_e_excedeu_limite}")
