from collections import Counter

#Frequência de palavras

frase = "O rato roeu a roupa do rei de roma, o rato fugiu quando o rei roeu o rato"
frase_sem_virgula = frase.replace(",", "")
frase_minuscula = frase_sem_virgula.lower()
palavras = frase_minuscula.split()
contagem = {}
for palavra in palavras:
    contagem[palavra] = contagem.get(palavra, 0) + 1
print(f'Contagem: {contagem}')

palavras_counter = Counter(palavras)
print(f'Counter: {palavras_counter}')