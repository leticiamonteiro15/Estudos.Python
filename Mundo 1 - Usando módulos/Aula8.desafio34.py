#Escreva um programa quee pergunte o salário de um funcionário e calcule o valor do seu aumento. Para salários superiores a R$1.250,00 calcule um aumento de 10% . Para os inferiores ou iguais, o aumento é de 15%.
import math
salario_atual= float(input('Qual seu salário atual? '))

if salario_atual > 1.250 :
    aumento= (10*salario_atual)/100 
    salario_novo= (salario_atual+aumento)
 
    print(f'Seu aumento foi de {aumento}, e seu salário novo é R${salario_novo}!')

else:
    aumento= (15*salario_atual)/100
    salario_novo= (salario_atual+aumento)

    print(f'Seu aumento foi de {aumento}, e seu salário novo é R${salario_novo}!')