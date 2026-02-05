#Elabore um programa onde o usuário digite uma frase com 3 palavras entre colchetes. Imprima apenas essas palavras.
frase = input("Digite uma frase com 3 palavras entre colchetes: ")
inicio = frase.find('[') + 1
fim = frase.find(']')
palavras_entre_colchetes = frase[inicio:fim]    
print("Palavras entre colchetes:", palavras_entre_colchetes)

# --- feito pelo github ---

# --- Meu código ---
frase = input("Digite uma frase com 3 palavras entre colchetes: ")
primeiroindiceabertura = frase.find('[') + 1
primeiroindicefechamento = frase.find(']')

segundoindiceabertura = frase.find('[', primeiroindicefechamento) + 1
segundoindicefechamento = frase.find(']', primeiroindicefechamento + 1
)

terceiroindiceabertura = frase.find('[', segundoindicefechamento) + 1
terceiroindicefechamento = frase.find(']', segundoindicefechamento + 1)

palavra1 = frase[primeiroindiceabertura:primeiroindicefechamento]
palavra2 = frase[segundoindiceabertura:segundoindicefechamento]
palavra3 = frase[terceiroindiceabertura:terceiroindicefechamento]
print("Palavras entre colchetes:", palavra1, palavra2, palavra3)
# --- Fim ---