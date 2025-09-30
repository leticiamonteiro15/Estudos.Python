#O mesmo professor do desafio anterior quer sortear  a ordem de aprtesentação de trabalhos dos alunos. Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada.
import  random
aluno1= input('Qual o nome do ALUNO 1?')
aluno2= input('Qual o nome do ALUNO 2?')
aluno3= input('Qual o nome do ALUNO 3?')
aluno4= input('Qual o nome do ALUNO 4?')
nomes=[aluno2,aluno3,aluno4, aluno1]
# Embaralhando a lista
random.shuffle(nomes)

# Exibindo a ordem sorteada
print(f"Ordem de apresentação: {nomes}")
