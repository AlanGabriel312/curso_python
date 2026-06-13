def soma(a:float, b:float, *args):
    valores = [a,b] + list[args]
    return sum(valores)

def media (a,b,*args)-> float:
    return soma(a,b,*args)/(len(args)+2)

a = float(input("Entre com o valor de a:"))
b = float(input("Entre com o valor de b:"))
c = float(input("Entre com o valor de c:"))

print("Média:", media(a,b,c))


#%%
def calc_imposto(preco:float ,tx_imposto_base:float ,**kwargs):
    
    imposto = preco*tx_imposto_base
    for i in kwargs:
        print(i, kwargs[i])
        imposto += preco*kwargs[i]
    return imposto

impostos_gerais = { 
    "municipio":0.01, 
    "estadual":0.005,
    "nacional":0.001
}

calc_imposto(100,0.3, **impostos_gerais)

# %%
