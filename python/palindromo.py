#Elabore um programa que identifique se uma string é um palíndromo ou não.
    

texto = input("Digite uma frase ou palavra: ")

# Remover espaços e converter para minúsculas
texto_limpo = texto.replace(" ", "").lower()

# Verificar se é palíndromo
if texto_limpo == texto_limpo[::-1]:
    print(f'"{texto}" é um palíndromo.')
else:
    print(f'"{texto}" não é um palíndromo.')