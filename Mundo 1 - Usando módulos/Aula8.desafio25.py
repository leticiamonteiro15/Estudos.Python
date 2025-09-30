#crie um programa que leia o nome de uma pessoa e diga se ela tem 'SILVA' no nome.
nome_completo= str(input('Qual seu nome completo? '))
tem_siva= 'SILVA' in nome_completo.upper()
print(tem_siva)
