#escreva um programa para aprovar um empréstimo bancário para a compra de uma casa. O prgograma vai perguntar o vzalor da casa, o salário do comprador e em quantos anos ele vai pagar. 
#calcule o valor da prestaçaõ mensal sabendo qur ele não pode exceder 30% do salário ou então será negado 

casa = float(input('Qual o valor da casa? '))
salario= float(input('Qual o salário? '))
tempo= int(input('Em quantos anos vai pagar?'))

meses= tempo*12
prestacao= casa/meses

porcentagemMax= (30*salario)/100

if prestacao <= porcentagemMax:
    print('O empréstimo foi \033[1;32mliberado!\033[m')
    print('Seu salário: {}{}{}' .format('\033[1;32m', salario, '\033[m'))
    print('Valor das prestações: R${}{}{} ' .format( '\033[1;32m'  ,prestacao,  '\033[m '))
    print('Meses: {}  Anos: {} ' .format(meses, tempo))

else:
     print('O empréstimo foi \033[1;31mrecusado!\033[m')