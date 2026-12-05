import csv
from datetime import datetime

linhas_limpas = []
total_corrigidas = 0
total_descartadas = 0
motivo_descarte = {}

with open("vendas_sujo.csv", mode="r", encoding="utf-8", newline="") as arquivo:
    arquivo_dict = csv.DictReader(arquivo)
    for linha in arquivo_dict:
        data = (linha.get("data_venda") or "").strip()
        produto = (linha.get("produto") or "").strip()
        quantidade = (linha.get("quantidade") or "").strip()
        valor = (linha.get("preco_unitario") or "").strip()
        if data == "":
            total_descartadas += 1
            motivo_descarte["data_vazia"] = motivo_descarte.get("data_vazia", 0) + 1
            continue
        elif quantidade == "":
            total_descartadas += 1
            motivo_descarte["quantidade_vazia"] = motivo_descarte.get("quantidade_vazia", 0) + 1
            continue
        elif produto == "":
            total_descartadas += 1
            motivo_descarte["produto_vazio"] = motivo_descarte.get("produto_vazio", 0) + 1
            continue
        elif valor == "":
            total_descartadas += 1
            motivo_descarte["preco_vazio"] = motivo_descarte.get("preco_vazio", 0) + 1
            continue
        qtd_int = int(quantidade)
        if qtd_int < 0:
            total_descartadas += 1
            motivo_descarte["quantidade_negativa"] = motivo_descarte.get("quantidade_negativa", 0) + 1
            continue
        corrigida = False
        produto_limpo = " ".join(produto.split())
        if produto_limpo != produto:
            produto = produto_limpo
            corrigida = True
        for formato in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                data_obj = datetime.strptime(data, formato)
                data_formatada = data_obj.strftime("%Y-%m-%d")
                if data_formatada != data:
                    data = data_formatada
                    corrigida = True
                break
            except ValueError:
                continue
        else:
            total_descartadas += 1
            motivo_descarte["data_invalida"] = motivo_descarte.get("data_invalida", 0) + 1
            continue
        valor_texto = valor.replace("R$", "").replace(" ", "").replace(",", ".")
        if valor_texto != valor:
            corrigida = True
        valor_float = float(valor_texto)

        if corrigida:
            total_corrigidas += 1

        linhas_limpas.append({
            "data_venda": data,
            "produto": produto,
            "quantidade": qtd_int,
            "preco_unitario": valor_float,
        })

with open("vendas_limpo.csv", mode="w", encoding="utf-8", newline="") as saida:
    campos = ["data_venda", "produto", "quantidade", "preco_unitario"]
    escritor = csv.DictWriter(saida, fieldnames=campos)
    escritor.writeheader()
    escritor.writerows(linhas_limpas)

print("Corrigidas:", total_corrigidas)
print("Descartadas:", total_descartadas)
print("Motivos:", motivo_descarte) 