#Faça um programa que leia um número de 0 a 9999 e mostre na tela cada um dos digitos separados.Por unidade, dezena, centena e milhar
numero = int(input('Escolha um número de 0 até 9999: '))
u= (numero//1) % 10
d= (numero//10) % 10
c= (numero//100) % 10
m= (numero//1000) % 10
print(f'Analisando o número {numero}')
print('UNIDADE:',u)
print(f'DEZENA: ', d)
print(f'CENTENA: ', c)
print(f'MILHAR:', m)
