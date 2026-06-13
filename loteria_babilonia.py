import random


numero_sorteio = random.randint(1,15)

tentativa = 0

while tentativa < 3:

    try:
        numero_usuario = int(input("Entre com o numero:"))
    except ValueError as err:
        print("Valor inválido!")
        continue

    if not 1 <= numero_usuario <= 15:
        print("Coloque um numero entre 1 e 15!")
        continue
    if numero_sorteio == numero_usuario:
        print("Parabens!")
        break
    elif numero_sorteio < numero_usuario:
        print("Numero muito alto")
    else:
        print("Numero muito baixo!")
    tentativa += 1
else:
    print("Você perdeu as tentativas!")
