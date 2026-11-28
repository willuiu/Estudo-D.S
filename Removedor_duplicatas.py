#Remover itens repetidos de uma lista
itens = "42, gato, M, 7, maçã, A, 15, gato, Z, 7, livro, A, 99, maçã, M, 23, sol, Z, 42"
itens_sem_virgula = itens.replace(",", "")
itens_lista = itens_sem_virgula.split()
sem_item_duplicado = []
itens_vistos = set()
for item in itens_lista:
    if item not in itens_vistos:
        itens_vistos.add(item)
        sem_item_duplicado.append(item)
print(sem_item_duplicado)  
