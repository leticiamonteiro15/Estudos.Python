#Um professor quer sortear um dos seus quatros alunos para apagar o quadro. Faça um programa que ajude el,lendo o nome deles e escrevendo o nome do escolhido
import  random
aluno1= input('Qual o nome do ALUNO 1?')
aluno2= input('Qual o nome do ALUNO 2?')
aluno3= input('Qual o nome do ALUNO 3?')
aluno4= input('Qual o nome do ALUNO 4?')
nomes=[aluno2,aluno3,aluno4, aluno1]
sorteio= random.choice(nomes)
print(f'O nome sorteado foi {sorteio}')