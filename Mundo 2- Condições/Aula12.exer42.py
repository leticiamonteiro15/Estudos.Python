#REFAÇA o desafio 35 dos triangulos, acrescentando o recurso de mostrar que tipo de triangulo será formado: - Equilatero= rodos os lados iguais - Isosceles: dois lados iguais -Escaleno: todos os lados diferentes
lado1= int(input('Qual o valor do primeiro lado?'))
lado2=int(input('Qual o valor do segundo lado?'))
lado3=int(input('Qual o valor do terceiro lado?'))


#Triagunlo: a soma dos comprimentos de quaisquer dois lados deve ser sempre maior que o comprimento do terceiro lado.

if lado1+lado2 > lado3 or lado2+lado3s>lado1 or lado3+lado1 > lado2:
    print('Otimo, temos um triângulo!')
        
else:
    print('Essas medidas não formam um triângulo')


#equilatero: todos os lados devem ser IGUAIS
if lado1 == lado2 == lado3:
    print('você tem um triângulo EQUILATERO')

#Isoceles  dois lados iguais 
elif lado1==lado2 or lado2==lado3 or lado3==lado1:
    print('Você tem um triangulo ISOCELES')

# -Escaleno: todos os lados diferentes 
else:
    print('Seu triangulo É escaleno')