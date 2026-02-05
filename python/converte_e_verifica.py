#Elabore um programa para que o usuário digite sua idade e mostre o tipo da variável antes e depois da conversão.
idade = input("Digite sua idade: ")
print("Tipo antes da conversão:", type(idade))
idade_convertida = int(idade)
print("Tipo depois da conversão:", type(idade_convertida))
#Em seguida,  o usuário informa sua altura em metros (por exemplo,
#1.75) e realizo a conversão para float, mostrando também o tipo da variável antes e depois da conversão.
altura = input("Digite sua altura em metros (por exemplo, 1.75): ")
print("Tipo antes da conversão:", type(altura))
altura_convertida = float(altura)
print("Tipo depois da conversão:", type(altura_convertida))
nome_completo = input("Digite seu nome completo: ")
print("Tipo da variável nome completo:", type(nome_completo))