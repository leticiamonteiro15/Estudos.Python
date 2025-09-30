#fAÇA UM PROGRAMA QUE LEIA TRÊRS NÚMEROS E MOSTRE QUAL é O MAIOR E QUAL É O MENOR
num1= int(input('Digite o 1º número: ')) 
num2=int(input('Digite o 2º número: ')) 
num3=int(input('Digite o 3º número: ')) 

maior= num1
menor= num1

if num2 > maior:
    maior= num2

if num3 > maior:
    maior= num3

print('O maior número foi: ', maior)

if num2 < menor:
    menor= num2
if num3 < menor:
    menor=num3

print('O menor número foi: ', menor)