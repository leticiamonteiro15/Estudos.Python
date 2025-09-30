#leia ALTURA e LARGURA de uma parede em METROS e mostre a qwuantidade necessaria de tinta.obs: cada litro 2m^2

altura= float(input('Qual a altura? '))
largura= float(input('Qual a largura? '))
mtotal= altura*largura
pintado= mtotal//2

print('Você precisa de {} baldes de tinta'.format(pintado))