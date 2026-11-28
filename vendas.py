"""
vendas.py
Parte de vendas do sistema.

Depende apenas de objetos "produto" com os atributos combinados:
codigo, nome, categoria, preco e quantidade (classe Produto de produto.py).
"""

# Dias da semana: o índice é o que usamos na matriz (0 = segunda ... 6 = domingo)
DIAS_SEMANA = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]

# matriz_vendas: {codigo_do_produto: [qtd_seg, qtd_ter, ..., qtd_dom]}
# Cada produto tem uma linha com 7 posições (uma por dia da semana).
matriz_vendas = {}

# historico_vendas: lista com um registro (dicionário) por venda realizada.
historico_vendas = []


def registrar_historico(produto, quantidade, dia_semana):
    """Guarda um registro da venda em historico_vendas.
    O preço é salvo junto, para o faturamento não mudar se o preço for alterado depois."""
    historico_vendas.append({
        "codigo": produto.codigo,
        "nome": produto.nome,
        "quantidade": quantidade,
        "preco_unitario": produto.preco,
        "total": quantidade * produto.preco,
        "dia_semana": dia_semana,
    })


def registrar_venda(produto, quantidade, dia_semana):
    """
    Registra a venda de 'quantidade' unidades do produto em 'dia_semana' (0 a 6).
    Retorna True se a venda foi feita, False se foi bloqueada (com aviso na tela).
    """
    # Validações: dia, quantidade e estoque disponível
    if not 0 <= dia_semana <= 6:
        print("⚠️  AVISO: dia da semana inválido (use 0 = segunda até 6 = domingo).")
        return False
    if quantidade <= 0:
        print("⚠️  AVISO: a quantidade vendida deve ser maior que zero.")
        return False
    if quantidade > produto.quantidade:
        print(f"⚠️  AVISO: estoque insuficiente de '{produto.nome}' "
              f"(disponível: {produto.quantidade}, pedido: {quantidade}).")
        return False

    # Venda válida: baixa o estoque
    produto.quantidade -= quantidade

    # Atualiza a matriz (cria a linha do produto na primeira venda)
    if produto.codigo not in matriz_vendas:
        matriz_vendas[produto.codigo] = [0] * 7
    matriz_vendas[produto.codigo][dia_semana] += quantidade

    # Guarda no histórico
    registrar_historico(produto, quantidade, dia_semana)

    print(f"✅ Venda: {quantidade}x {produto.nome} ({DIAS_SEMANA[dia_semana]}) "
          f"= R$ {quantidade * produto.preco:.2f} | estoque restante: {produto.quantidade}")
    return True


def calcular_quantidade_vendida(codigo, dia_semana=None):
    """Total vendido de um produto na semana, ou só em um dia se 'dia_semana' for informado."""
    linha = matriz_vendas.get(codigo)
    if linha is None:
        return 0
    if dia_semana is None:
        return sum(linha)
    return linha[dia_semana]


def calcular_faturamento_dia(dia_semana):
    """Soma o valor (R$) de todas as vendas feitas em um dia da semana."""
    return sum(v["total"] for v in historico_vendas if v["dia_semana"] == dia_semana)


def identificar_produto_mais_vendido():
    """Retorna (codigo, quantidade_total) do produto mais vendido, ou None se não houve vendas."""
    if not matriz_vendas:
        return None
    codigo = max(matriz_vendas, key=lambda c: sum(matriz_vendas[c]))
    return codigo, sum(matriz_vendas[codigo])
