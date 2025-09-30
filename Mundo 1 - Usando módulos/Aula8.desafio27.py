#faça um programa que leia o nome completo  de uma pessoa, mostrando em seguida, o primiero e o último nomoe separadamente
nome= str(input('Insira seu nome completo: ')).strip()
primeiro_nome= nome.split()
print('Seu nome ocmpleto: ', nome)
print('Seu primeiro nome: ',primeiro_nome[0])
print('Seu último nome:', primeiro_nome[-1])
