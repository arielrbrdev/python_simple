#Elabore um programa que receba o nome e último sobrenome de uma pessoa e crie um e-mail institucional no formato nome.ultimosobrenome@empresa.com
nome = input("Digite seu nome: ")
sobrenome = input("Digite seu último sobrenome: ")
email_institucional = f"{nome.lower()}.{sobrenome.lower()}@empresa.com"
print("Seu e-mail institucional é:", email_institucional)   