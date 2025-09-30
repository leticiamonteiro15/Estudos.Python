#Desenvolva um prgorama que pergunte a distancia de uma viagem em KM. Calcule o preço da passagem, cobrando R$0.50 por KM para viagens de até 200km e R$0.45 para viagens mais longas. 
distancia= float(input('Qual a distância percorrida em KM? '))

if distancia <=200:
    passagem1= distancia*0.50
    print(f'O valor da passagem é {passagem1}')
else:
    passagem2= distancia*0.45
    print(f'O valor da passagem é {passagem2}')