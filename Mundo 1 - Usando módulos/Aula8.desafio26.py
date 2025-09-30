#crie um programa que leia uma frase pelo teclado e mostre: 1. Quantos vezes aparece o 'A'| 2.Em que posição ele aparece pela primeira vez | 3. Em que posição aparece pela última vez
frase= str(input('Digite uma frase: '))
frase= frase.strip(' ')
frasemaior= frase.upper()
Quantidade_A= frasemaior.count('A')
print("A letra 'A' aparece " , Quantidade_A, "vezes")

primeiraposicao= frasemaior.find("A") + 1
ultimaposicao= frasemaior.rfind('A') + 1
print('A primeira letra esta na', primeiraposicao, "º posição")
print('A última letra esta na ', ultimaposicao, "º posição")