#leia o salário e mostre o NOVO com 15% de aumento.
salario= float(input('Qual seu salário atual? '))
aumento= (15*salario)/100 
novosalario= salario+ aumento
print('Seu salário antigo era R${}, e você recebeu um aumento de R${}. SEU NOVO SALÁRIO R${} ' .format(salario,aumento,novosalario))
