
dicionario_frases = {}

while True:
    frase = input("Insira uma frase:")

    if frase == "":
        break
    
    if frase not in dicionario_frases:
        dicionario_frases[frase] = 1
    else:
        dicionario_frases[frase] += 1

for chave, valor in dicionario_frases.items():
    print(chave, "->", valor)
