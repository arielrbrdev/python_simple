#Elabore um programa que solicite o nome de uma cidade e estado e mostre essa informação.
cidade = input("Digite o nome da cidade: ")
estado = input("Digite o nome do estado: ")
localizacao = cidade + " - " + estado
print("Localização:", localizacao)
#Em seguida, o usuário informa uma sigla de país (por exemplo, BR, US, IN) e concatene essa sigla ao final da string anterior, separada por uma barra (/). Mostrando a string final.
sigla_pais = input("Digite a sigla do país (por exemplo, BR, US, IN): ")
localizacao_com_pais = localizacao + "/" + sigla_pais
print("Localização completa:", localizacao_com_pais)