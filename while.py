saldos =0
count = 0

while True:
    saldo = (input("Entre com o saldo:"))
    if saldo == "":
        break
    saldos += float(saldo)
    

print(saldos)