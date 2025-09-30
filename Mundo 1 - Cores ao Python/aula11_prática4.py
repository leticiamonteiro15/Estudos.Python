from datetime import date
ano_atual= date.today().year

nome= input('Oi tudo bem? Qual seu nome? ')
nascimento= int(input('Qual o ano do seu nascimento? '))
idade= ano_atual - nascimento
cor= input('Qual cor você gostaria no seu nome? AZUL[1] ou ROSA[2]?')

if cor == '1' :
    print('Que prazer ter você aqui , {}{}{}!' .format('\033[1;34m', nome,'\033[m'))
    print('Atualmente você tem {}{}{}'.format('\033[1;34m',idade, '\033[m'))    

if cor == '2' :
    print('Que prazer ter você aqui , {}{}{}!' .format('\033[1;31m', nome,'\033[m'))
    print('Atualmente você tem {}{}{}'.format('\033[1;31m',idade, '\033[m'))  