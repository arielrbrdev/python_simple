#Você recebeu a seguinte string de rastreamento de uma nota fiscal eletrônica:
#registro =
#"NF:BR-2025/09/03-INV-004587|Total=R$12.345,67|Status=APROVADO"
#Extraia a seguintes informações utilizando fatiamento:
#1 - Extraia o código do país (BR).
#2 - Pegue a data completa (2025/09/03) e, a partir dela, extraia ano, mês e dia
#separadamente.
#3 - Extraia o número da nota (INV-004587) e mostre apenas os 3 últimos dígitos.
#4 - Recupere o valor total (R$12.345,67).
#5 - Capture o status (APROVADO) e mostre também ele invertido (ODAVORPA).
#6 - Faça uma “amostragem” da data pegando um caractere a cada 2 posições.

registro = "NF:BR-2025/09/03-INV-004587|Total=R$12.345,67|Status=APROVADO"
# 1 - Código do país
codigo_pais = registro[3:5]
# 2 - Data completa e separação
data_completa = registro[6:16]
ano = data_completa[0:4]
mes = data_completa[5:7]
dia = data_completa[8:10]
# 3 - Número da nota e últimos 3 dígitos
numero_nota = registro[17:27]
ultimos_tres_digitos = numero_nota[-3:]
# 4 - Valor total
valor_total = registro[35:46]
# 5 - Status e invertido
status = registro[54:62]
status_invertido = status[::-1]
# 6 - Amostragem da data
amostragem_data = data_completa[::2]
# Exibindo os resultados
print(f"Código do país: {codigo_pais}")
print(f"Data completa: {data_completa} (Ano: {ano}, Mês: {mes}, Dia: {dia})")
print(f"Número da nota: {numero_nota} (Últimos 3 dígitos: {ultimos_tres_digitos})")
print(f"Valor total: {valor_total}")
print(f"Amostragem da data (um caractere a cada 2 posições): {amostragem_data}")
