class Produto:
    _proximo_codigo = 1

    def __init__(self, nome: str, categoria: str, preco: float, quantidade: int):
        self.codigo = Produto._proximo_codigo
        Produto._proximo_codigo += 1
        self.nome = nome
        self.categoria = categoria if categoria.strip() else "Sem categoria"
        self.preco = preco if preco > 0 else 0.0
        self.quantidade = quantidade if quantidade >= 0 else 0
