#Crie um programa que leia o nome COMPLETO da pessoa e... 1.mostre todos ocm letras maiusculas, 2.todas com minuscula, 3.Quantas letras tem sem considerar os espaços, 4.quantas letras o primeiro nome
nome_completo = str(input('Qual seu nome completo? ')).strip()
maiusculo= print("1. letra maiusculas: ", nome_completo.upper())
minusculo= print("2. letra minusculas: ", nome_completo.lower())
print('3. Quantidade de letras: ', len(nome_completo)- nome_completo.count(' '))
primeiro_nome= nome_completo.split()
print('Primeiro nome: ', primeiro_nome[0])
