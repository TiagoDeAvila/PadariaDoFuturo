from produto import Produto

MAX_PRODUTOS = 20
LIMITE_ESTOQUE_BAIXO = 5

produtos = []

def cadastrar_produto(nome: str, categoria: str, preco: float, quantidade: int) -> str:
    if len(produtos) >= MAX_PRODUTOS:
        return f"ERRO: limite máximo de {MAX_PRODUTOS} produtos atingido."
    
    nome_limpo = nome.strip()
    if not nome_limpo:
        return "ERRO: o nome não pode ficar vazio."
    
    for p in produtos:
        if p.nome.lower() == nome_limpo.lower():
            return f"ERRO: já existe um produto chamado '{p.nome}'."
            
    if preco <= 0:
        return "ERRO: o preço deve ser maior que zero."
        
    if quantidade < 0:
        return "ERRO: a quantidade inicial não pode ser negativa."

    novo = Produto(nome_limpo, categoria, preco, quantidade)
    produtos.append(novo)
    return f"OK: produto cadastrado com o código {novo.codigo}."

def listar_produtos() -> list:
    return list(produtos)

def buscar_por_codigo(codigo: int):
    for p in produtos:
        if p.codigo == codigo:
            return p
    return None

def buscar_por_nome(trecho: str) -> list:
    busca = trecho.strip().lower()
    return [p for p in produtos if busca in p.nome.lower()]

def repor_estoque(codigo: int, unidades: int) -> str:
    produto = buscar_por_codigo(codigo)
    if produto is None:
        return f"ERRO: produto de código {codigo} não encontrado."
    if unidades <= 0:
        return "ERRO: a quantidade reposta deve ser maior que zero."
        
    produto.quantidade += unidades
    return f"OK: estoque de {produto.nome} agora é {produto.quantidade}."

def alterar_preco(codigo: int, novo_preco: float) -> str:
    produto = buscar_por_codigo(codigo)
    if produto is None:
        return f"ERRO: produto de código {codigo} não encontrado."
    if novo_preco <= 0:
        return "ERRO: o preço deve ser maior que zero."
        
    produto.preco = novo_preco
    return f"OK: novo preço de {produto.nome} é R$ {produto.preco:.2f}."

def calcular_valor_total_estoque() -> float:
    return sum(p.preco * p.quantidade for p in produtos)

def listar_estoque_baixo() -> list:
    return [p for p in produtos if p.quantidade < LIMITE_ESTOQUE_BAIXO]
