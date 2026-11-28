import estoque
import vendas

LARGURA = 72
DIAS_CURTOS = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]


def _titulo(texto: str):
    print("=" * LARGURA)
    print(texto)
    print("=" * LARGURA)


def _linha():
    print("-" * LARGURA)


def formatar_moeda(valor: float) -> str:
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def imprimir_estoque(lista_produtos=None, titulo="ESTOQUE ATUAL - Padaria Pão Quente"):
    if lista_produtos is None:
        lista_produtos = estoque.listar_produtos()

    _titulo(titulo)
    if not lista_produtos:
        print("Nenhum produto encontrado.")
        _linha()
        return

    print(f"{'Cód':<5} {'Nome':<22} {'Categoria':<15} {'Preço':>12} {'Qtd':>8}")
    _linha()
    for p in lista_produtos:
        print(f"{p.codigo:<5} {p.nome[:22]:<22} {p.categoria[:15]:<15} {formatar_moeda(p.preco):>12} {p.quantidade:>8}")
    _linha()
    print(f"Valor total em estoque: {formatar_moeda(estoque.calcular_valor_total_estoque())}")


def imprimir_resultado_busca(encontrados: list, trecho: str):
    imprimir_estoque(encontrados, titulo=f"RESULTADO DA BUSCA POR: '{trecho}'")


def imprimir_vendas_da_semana():
    _titulo("RELATÓRIO DE VENDAS DA SEMANA (UNIDADES)")
    produtos = estoque.listar_produtos()
    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    cabecalho = f"{'Produto':<20}" + "".join(f"{d:>6}" for d in DIAS_CURTOS) + f"{'Total':>8}"
    print(cabecalho)
    _linha()

    totais_dia = [0] * 7
    total_geral = 0

    for p in produtos:
        linha_vendas = vendas.matriz_vendas.get(p.codigo, [0] * 7)
        total_prod = sum(linha_vendas)
        total_geral += total_prod

        for i in range(7):
            totais_dia[i] += linha_vendas[i]

        valores_dias = "".join(f"{qtd:>6}" for qtd in linha_vendas)
        print(f"{p.nome[:20]:<20}{valores_dias}{total_prod:>8}")

    _linha()
    rodape_dias = "".join(f"{t:>6}" for t in totais_dia)
    print(f"{'Total do dia':<20}{rodape_dias}{total_geral:>8}")


def imprimir_estoque_baixo():
    baixos = estoque.listar_estoque_baixo()
    _titulo(f"ALERTA DE ESTOQUE BAIXO (< {estoque.LIMITE_ESTOQUE_BAIXO} unidades)")
    if not baixos:
        print("Nenhum produto com estoque baixo.")
        return

    for p in baixos:
        print(f"- Cód. {p.codigo} | {p.nome} ({p.categoria}): {p.quantidade} unidade(s)")


def imprimir_fechamento(historico_geral: list):
    _titulo("FECHAMENTO DA SEMANA - Padaria Pão Quente")
    print("Faturamento por dia:")

    faturamentos = [vendas.calcular_faturamento_dia(d) for d in range(7)]
    for i, dia in enumerate(DIAS_CURTOS):
        print(f"  {dia}  {formatar_moeda(faturamentos[i]):>12}")

    _linha()
    fat_total = sum(faturamentos)

    mais_vendido = vendas.identificar_produto_mais_vendido()
    if mais_vendido:
        prod = estoque.buscar_por_codigo(mais_vendido[0])
        nome_mais_vendido = f"{prod.nome} ({mais_vendido[1]} un.)" if prod else "N/A"
    else:
        nome_mais_vendido = "Nenhuma venda registrada"

    if fat_total > 0:
        idx_melhor_dia = faturamentos.index(max(faturamentos))
        melhor_dia = DIAS_CURTOS[idx_melhor_dia]
    else:
        melhor_dia = "Nenhuma venda registrada"

    print(f"Faturamento total da semana: {formatar_moeda(fat_total)}")
    print(f"Produto mais vendido: {nome_mais_vendido}")
    print(f"Dia de maior faturamento: {melhor_dia}")
    print(f"Valor total em estoque: {formatar_moeda(estoque.calcular_valor_total_estoque())}")
    print(f"Produtos com estoque baixo: {len(estoque.listar_estoque_baixo())}")
    print(f"Operações registradas: {len(historico_geral)}")


def imprimir_historico(historico_geral: list):
    _titulo("HISTÓRICO DE OPERAÇÕES")
    if not historico_geral:
        print("Nenhuma operação registrada.")
        return

    for i, item in enumerate(historico_geral, start=1):
        print(f"{i:03d} | {item}")
