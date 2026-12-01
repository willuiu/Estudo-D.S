def calcular_media(numeros):
    """
    calcula a media de n numeros em uma lista
    """
    if not numeros:
        raise ValueError("A lista não pode estar vazia")
    acumulador = 0
    for i in numeros:
        acumulador = acumulador + i
    return acumulador / len(numeros)
assert calcular_media([10, 20, 30]) == 20.0
####################################################################
def calcular_mediana(numeros):
    """
    calcula a mediana de n numeros em uma lista
    """
    if not numeros:
        raise ValueError("A lista não pode estar vazia")
    numeros_ordenados = sorted(numeros)
    numero = len(numeros_ordenados)
    meio = numero // 2
    if numero % 2 == 1:
        return numeros_ordenados[meio]
    return (numeros_ordenados[meio - 1] + numeros_ordenados[meio]) / 2

assert calcular_mediana([10, 2, 6]) == 6
####################################################################
def moda(numeros):
    """
    Pega uma lista de numeros e mostra a moda
    """
    if not numeros:
        raise ValueError("A lista não pode estar vazia")
    frequencia = {}
    for numero in numeros:
        frequencia[numero] = frequencia.get(numero, 0) + 1
    return max(frequencia, key=lambda numero: frequencia[numero])

assert moda([1, 2, 2, 3, 4]) == 2
assert moda([-5, -1, -5, 0]) == -5
####################################################################
def desvio_padrao(numeros):
    """
    Pega uma lista de numeros e calcula o desvio padrao
    """
    if not numeros:
        raise ValueError("A lista não pode estar vazia")
    acumulador_media = 0
    acumulador_desvio = 0
    for i in numeros:
        acumulador_media += i
    media = acumulador_media / len(numeros)
    for x in numeros: 
        desvio = (x - media) ** 2
        acumulador_desvio += desvio
    media_desvio = acumulador_desvio / len(numeros)
    resultado = media_desvio ** 0.5
    return resultado

assert desvio_padrao([10, 10, 10]) == 0.0
####################################################################
def normalizacao_minmax(numeros):
    """
    Pega uma lista de numeros e normaliza
    """
    if not numeros:
        raise ValueError("A lista não pode estar vazia")     
    normalizado = []
    min_calculo = min(numeros)
    minmax_calculo = max(numeros) - min(numeros)
    if minmax_calculo == 0:
        raise ValueError("Minmax não pode resultar em zero")
    for i in numeros:
        i_norm = (i - min_calculo)/ ( minmax_calculo )
        normalizado.append(i_norm)
    return normalizado

assert normalizacao_minmax([10, 20, 30]) == [0.0, 0.5, 1.0]
####################################################################    
def remover_outliers_iqr(numeros):
    """
    Pega uma lista de numeros e remove os outliers no padrão IQR
    """
    if not numeros:
        raise ValueError("A lista não pode estar vazia")
    numeros_ordenados = sorted(numeros)
    meio = len(numeros_ordenados) // 2
    if len(numeros_ordenados) % 2 == 1:
        q1 = calcular_mediana(numeros_ordenados[:meio])
        q3 = calcular_mediana(numeros_ordenados[meio + 1:])
    else:
        q1 = calcular_mediana(numeros_ordenados[:meio])
        q3 = calcular_mediana(numeros_ordenados[meio:])
    calculo_iqr = q3 - q1
    limite_inferior = q1 - 1.5 * calculo_iqr
    limite_superior = q3 + 1.5 * calculo_iqr
    return [x
      for x in numeros_ordenados
      if limite_inferior <= x <= limite_superior]
      
assert remover_outliers_iqr([15, 12, -50, 14, 10, 200, 16, 13, 18]) == [10, 12, 13, 14, 15, 16, 18, ]
####################################################################
def limpar_texto(texto):
    texto_minusculo = texto.lower()
    texto_limpo = " ".join(texto_minusculo.split())
    return texto_limpo

assert limpar_texto("  OLÁ   MUNDO  ") == "olá mundo"
####################################################################
def moeda_float(valor):
    valor_maiusculo = str(valor).upper()
    valor_sem_brl = valor_maiusculo.replace("BRL", "")
    valor_sem_rs = valor_sem_brl.replace("R$", "")
    valor_sem_ponto = valor_sem_rs.replace(".", "")
    valor_virgula_ponto = valor_sem_ponto.replace(",", ".")
    valor_limpo = "".join(valor_virgula_ponto.split())
    return float(valor_limpo)

assert moeda_float("R$ 1.250,50") == 1250.50
#################################################################### 