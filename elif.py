
print("Vendendo Água! Escolha a que desejar: \n\n1- Água Mineral Natural\n2 - Água Mineral com Gás")
tipo_agua = int(input("Tipo: "))

print("\nQuantas garrafas deseja ?")
numero_garrafa = int(input("Quantidade: \n"))


if tipo_agua == 1:
    preco_final1 = 1.50 * numero_garrafa
    print("Água Mineral Natural escolhida, pague R$", preco_final1)
else:
    preco_final2 = 2.50 * numero_garrafa
    print("Água Mineral com Gás escolhida, pague R$", preco_final2)

