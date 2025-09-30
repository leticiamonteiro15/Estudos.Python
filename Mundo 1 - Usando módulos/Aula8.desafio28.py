#Escreva um programa onde o computador vai pensar em um número inteiro entre 0 e  5 para o usuário  tentar descobrir qual foi o número escolhido pelo computador. O rograma deverá escrever na tela se o usúario venceu ou perdeu
import random
from time import sleep
number= [1,2,3,4,5]
numero_escolhido= random.choice(number)
print ("---" * 20)
print('Pensei em um número.. de 1 até 5...')
tentativa_usuario= int(input('Acha que foi qual? '))
sleep(2)
if tentativa_usuario == numero_escolhido:
        print(f'Parabéns, você acertou! O número escolhido foi: {numero_escolhido}')
else:
    print(f'Infelizmente, você errou! O número escolhido era {numero_escolhido}')