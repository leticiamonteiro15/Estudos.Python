#leia duas notas de um aluno e calcule sua media. Mostrando uma mensagem no final, de acordo com a média atingida: - Média abaixo de 5.0 (reprovado) - Média entre 5.0 e 6.9 (recuperação) - Média 7.0 ou superior(aprovado)

nota1= float(input('Digite a sua 1º nota: '))
nota2= float(input('Digite a sua 2º nota: '))

media= (nota1+nota2)/2

if media < 5:
    print('\033[1;31mREPROVADO\033[m')

elif  5 < media < 6.9:
    print('\033[1;33mRECUPERAÇÃO\033[m')
else:
    print('\033[1;32mAPROVADO\033[m')