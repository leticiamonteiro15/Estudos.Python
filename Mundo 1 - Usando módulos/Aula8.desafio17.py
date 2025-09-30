# faça um programa que leia o comprimento do cateto oposto a do cateto adjacente de um triangulo retangulo. Calcule e mostre o comprimento da hipotenusa
import math
cateto_oposto=  int(input("Digite a medida do CATETO OPOSTO: "))
cateto_adjacente= int(input("Digite a medida do CATETO ADJACENTE: "))
hipotenusa_aso_quadrado= (math.pow(cateto_oposto, 2)) + (math.pow(cateto_adjacente,2))
hipotenusa= math.sqrt(hipotenusa_aso_quadrado)
print(f'A hipotenusa do trinagulo retângulo, com base nas medidas dadas, é: {hipotenusa}')