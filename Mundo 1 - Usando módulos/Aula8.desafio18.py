#Faça umprograma que leia um ãngulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo
import math
angulo= int(input('Digite um angulo de sua preferência: '))
num_radiano= math.radians(angulo)
seno= math.sin(num_radiano)
cosseno= math.cos(num_radiano)
tangente= math.tan(num_radiano)
print(f'O angulo {angulo}, tem seno= {seno}, cosseno={cosseno}e tangente= {tangente}')