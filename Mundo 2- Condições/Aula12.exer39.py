#leia o ano que nascimento de um jovem e informa de acordo ocm sua idade: -Se ela aindfa vai se laistar ao serviço militAR. - sE é a hora de se alistar. - Se já passou do tempo do alistamento. 
#Seu programa tbm deverá mopstra o tempo que falta ou que passou do prazo.

from datetime import date
ano_atual= date.today().year

ano_nascimento= int(input('Qual o ano do seu nascimento? '))
idade= (ano_atual) - (ano_nascimento)
print('Sua idade é {}{}{}'.format('\033[1;34m', idade, '\033[m'))

if idade == 18:
    print('Parabéns, você já é MAIOR e pode se alistar!')

elif idade > 18:
    atraso= idade-18
    print('Você está atrasado {}{}{} anos' .format( '\033[1;34m', atraso, '\033[m'))

else:
    falta= 18 - idade
    print('Opa você ainda é menor, faltam {}{}{} anos para você se alistar!'.format('\033[1;34m', falta, '\033[m'))