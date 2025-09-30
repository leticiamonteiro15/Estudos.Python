#programa que leia DOIS NUMEROS interios e compare-os. Mostrando na tela uma mensagerm: - O primeiro valor é MAIOR, - O segundo valor é MAIOR, - não existe valor maior, os dois são ougais
num1= int(input('Digite um número: '))
num2= int(input('Digite um número: '))

maior = num1

if num2 > maior:
    maior=num2
    print('O segundo valor é maoir')

elif maior > num2:
    print('O primeiro número é maior')
                                                                                     
else:
    print('os números são iguais')