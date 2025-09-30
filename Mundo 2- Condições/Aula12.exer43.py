#desenvolva uma lógica que leia a altura de uma pessoa, calcule seu IMC e mostre seu statud, de acordo com a tabela abaixo: -Abaixo de 18.5= abaixo do peso - Entre 18.5 a 25= Peso ideal - 25  ate 30= sdobrepeso -30 ate 40= obesidade -acima de 40= obesidade mórbida
print('--------------IMC---------------')
print('ABAIXO DO PESO: 18.5')
print('PESO IDEAL: 18.5 ATÉ 25')
print('SOBREPESO: 25 até 30')
print('OBESIDADE: 30 até 40')
print('OBESIDADE MÓRBIDA: acima de 40')
print('--------------------------------')

peso= float(input('Qual seu peso? '))
altura= float(input('Qual a sua altura? '))
IMC= peso/ (altura * altura)
print('Seu IMC:',IMC)

if IMC < 18.5:
    print('Você está ABAIXO DO PESO')

elif  18.5 < IMC <= 25:
    print('Você está no PESO IDEAL')

elif  25 < IMC <= 30:
    print('Você está no SOBREPESO')

elif  30 < IMC <= 40:
    print('Você está em OBESIDADE')

else: 
    print('Você está em OBESIDADE MÓRBIDA!')