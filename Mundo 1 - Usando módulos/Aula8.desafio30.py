#Cri um programa que leia um número inteiro e mostre na tela se ele é PAR ou IMPAR
numero= int(input('Escolha um número: '))

if (numero % 2 == 0):
    print(f'O {numero} número é PAR!')
else:
    print(f'O {numero} número é IMPAR!')