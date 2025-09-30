#Faça um programa que leia um ano qualquer e mostre se ele é BISSEXTO
from datetime import date
ano_atual= int(input('Quer descobrir se o ano é BISSEXTO ou não? Se você quer atualizar o ano ATUAL(digite 0). Escolha o ano escolhido: '))
if ano_atual == 0:
    ano_atual= date.today().year
if ano_atual % 4 == 0 and ano_atual % 100 != 0 or ano_atual %400 == 0: 
    print('Você está em um a no BISSEXTO!')
else:
    print(f'{ano_atual} é um ano normal! Não é BISSEXTO')
 