#Somar mesmo valor de dict
vendas = [
    {"categoria": "hardware", "valor": 1450.00},
    {"categoria": "perifericos", "valor": 280.50},
    {"categoria": "jogos", "valor": 199.90},
    {"categoria": "hardware", "valor": 3200.00},
    {"categoria": "perifericos", "valor": 120},
    {"categoria": "jogos", "valor": 349.90},
    {"categoria": "hardware", "valor": 890.75},
]
total_por_categoria = {}
for venda in vendas:
    categoria = venda["categoria"]
    valor = venda["valor"]

    total_por_categoria[categoria] = (total_por_categoria.get(categoria, 0) + valor)
print(total_por_categoria)
