#escreva um programa que leia as velocidade de um carro. sE ELa ultrapassar 80km/h mostre a mensagem dizendo    que ele foi multado. A multa vai custar R$7,00 POR CADA KM ACIMA DO LIMITE
velocidade= float(input('Qual a velocidade do carro? '))

if velocidade > 80 :
    multado= velocidade*7
    print(f'Você recebeu uma multa, e terá que pagar R$ {multado}')
else:
    print('Parabéns! Você respeitou o limite de velocidade e não será multado. Boa viagem!')