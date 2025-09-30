#Crie um programa que leia um número REAL (quebrado), e mostre na tela apenas a porção inteira
import math
num = float(input('Digite um número real: '))
num_int = math.trunc(num)
print(f'O número escolhido {num}, no formato INTEIRO, equivale a : {num_int}' )