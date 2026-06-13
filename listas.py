idades = []

while True:
    idade = input("Adicione uma idade: ")
    
    if idade == "":
        break
    idades.append(int(idade))    

print("Idades na lista: ",idades)

media_idades = sum(idades)/len(idades)
print("Média das idades na lista: ", media_idades)

print("Idade mínima na lista: ", min(idades))
print("Idade máxima na lista: ", max(idades))


