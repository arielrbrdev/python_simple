#Leia um nome com exatamente 3 palavras (ex.: João Pedro Silva) e imprima SILVA, João P. (sobrenome em maiúsculas e inicial do meio com ponto no final).
nome_completo = input("Digite um nome com exatamente 3 palavras: ")
# Dividindo o nome em partes
partes_nome = nome_completo.split()
# Extraindo as partes necessárias
sobrenome = partes_nome[2].upper()
primeira_inicial = partes_nome[1][0].upper()
# Formatando o resultado
resultado = f"{sobrenome}, {partes_nome[0]} {primeira_inicial}."
print(resultado)