#Lista de alunos com list comprehension

alunos = [{"nome": "Julia", "media": 6.5}, 
          {"nome": "Pedro", "media": 4.5}, 
          {"nome": "Mariana", "media": 10.0}, 
          {"nome": "Lucas", "media": 6.0}, 
          {"nome": "Ana", "media": 9.5}, 
          {"nome": "Rafael", "media": 8.0}, 
          {"nome": "Beatriz", "media": 7.5}]
aprovados = [aluno for aluno in alunos if aluno["media"] >= 6]
aprovados_ordenados = sorted(aprovados, key=lambda aluno: aluno["media"])
for aprovado in aprovados_ordenados:
    print(f'{aprovado["nome"]}, {aprovado["media"]}')