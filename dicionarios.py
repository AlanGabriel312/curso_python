dicionario_frutas = {
    "maca":"1,50",
    "banana":"2,75",
    "uva":"1,90",
    "pera":"1,25",
    "laranja":"0,65",
    "limao":"1,25",
    "goiaba":"2,15",
    "abacaxi":"3,20",
    "jaca":"5,80"
}

fruta_escolhida = input("Escolha uma fruta dentre estas:\n- maca  - banana  - uva\n- pera  -laranja  -limao\n-goiaba  -abacaxi  -jaca\n Escolha: ")

if fruta_escolhida in dicionario_frutas:
    print("Fruta escolhida:",fruta_escolhida,"\nValor a pagar: R$",dicionario_frutas[fruta_escolhida])
else:
    print("Entre com um valor válido!")
