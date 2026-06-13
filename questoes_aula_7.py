
    # Terceira questão Aula 8
    # Enunciado: Faça um programa que lê o salário de um número e arredonde-o
    # para baixo (floor) se ele for positivo e para cima (ceil) se ele for negativo.

    # Aluna: Maysa Carvalho Quintino Ferreira
import math

print("Terceira questão - Aula 8")

numero = float(input("Informe o número:"))

if numero > 0:
    numero_pos = math.floor(numero)
    print("O número positivo",numero,"foi arredonado para", numero_pos)
else:
    numero_neg = math.ceil(numero)
    print("O número negativo",numero,"foi arredonado para", numero_neg)
