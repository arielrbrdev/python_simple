#Elabore um programa onde o usuário informa um horário no formato
#hh:mm (24h) e um tempo adicional em minutos. O programa deve calcular e
#exibir o horário resultante, também no formato hh:mm. Você deve
#considerar: A soma pode ultrapassar 24h, então o horário deve “girar o
#relógio”.
input_horario = input("Informe um horário no formato hh:mm (24h): ")
input_tempo = int(input("Informe um tempo adicional em minutos: "))

# Separar horas e minutos do horário de entrada
horas = int(input_horario.split(":")[0])
minutos = int(input_horario.split(":")[1])
# Calcular o total de minutos
total_minutos = horas * 60 + minutos + input_tempo
# Calcular as horas e minutos resultantes
horas_resultantes = (total_minutos // 60) % 24
minutos_resultantes = total_minutos % 60
# Formatar o horário resultante no formato hh:mm
horario_resultante = f"{horas_resultantes:02d}:{minutos_resultantes:02d}"
print(f"Horário resultante: {horario_resultante}")  