#a confederação nacional precisa de um programa que leia o ano de nascimento de um atleta e mostre sua categoria, de acordo com a idade: - Ate 9 anos: MIRIM - Ate 14 anos:INFANTIL -Ate 19 anos: JUNIOR -Ate 20 anos: SENIOR -Acima: MASTER
from datetime import date
ano_atual= date.today().year
print(ano_atual)
ano_nascimento= int(input('ANO DE NASCIMENTO: '))
idade = ano_atual - ano_nascimento
print (f'Sua idade é {idade}')

if idade <= 9:
    print('Você se encaixa na categoria \033[4;32mMIRIM\033[m')

elif 9 < idade <= 14:
    print('Você se encaixa na categoria \033[4;32mINFANTIL\033[m')


elif 14 < idade <= 19:
    print('Você se encaixa na categoria \033[4;32mJUNIOR\033[m')  


elif 14 < idade <= 19:
    print('Você se encaixa na categoria \033[4;32mJUNIOR\033[m')  



elif 19< idade <= 20:
    print('Você se encaixa na categoria \033[4;32mSENIOR\033[m')  

else:
     print('Você se encaixa na categoria \033[4;32mMASTER\033[m')  
