import estoque
import vendas
import relatorio

historico_geral = []


def ler_inteiro(mensagem: str) -> int:
    while True:
        try:
            return int(input(mensagem).strip())
        except ValueError:
            print("Valor inválido: digite um número inteiro.")


def ler_decimal(mensagem: str) -> float:
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(texto)
            if valor == valor and valor not in (float("inf"), float("-inf")):
                return valor
        except ValueError:
            pass
        print("Valor inválido: digite um número, como 5,50.")


def ler_texto(mensagem: str) -> str:
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Este campo não pode ficar vazio.")


def registrar_operacao(descricao: str):
    historico_geral.append(descricao)


def carregar_dados_iniciais():
    # Quadro 11 - Produtos iniciais
    iniciais = [
        ("Pão francês", "Pães", 0.75, 200),
        ("Pão de queijo", "Salgados", 4.50, 60),
        ("Bolo de cenoura", "Doces", 28.00, 6),
        ("Sonho", "Doces", 6.00, 25),
        ("Café coado", "Bebidas", 5.00, 80),
    ]
    for nome, cat, preco, qtd in iniciais:
        res = estoque.cadastrar_produto(nome, cat, preco, qtd)
        if res.startswith("OK:"):
            registrar_operacao(f"Cadastro: {nome}")

    # Quadro 12 - Vendas iniciais (dias 0=Seg, 1=Ter, 2=Qua)
    vendas_iniciais = [
        (1, 120, 0), (2, 15, 0), (5, 30, 0),
        (1, 60, 1),  (3, 2, 1),
        (4, 10, 2),  (2, 20, 2), (5, 25, 2),
    ]
    for cod, qtd, dia in vendas_iniciais:
        prod = estoque.buscar_por_codigo(cod)
        if prod and vendas.registrar_venda(prod, qtd, dia):
            total = qtd * prod.preco
            dia_str = relatorio.DIAS_CURTOS[dia]
            registrar_operacao(f"Venda: {qtd} x {prod.nome} ({dia_str}) = {relatorio.formatar_moeda(total)}")


def mostrar_menu():
    print("\n" + "=" * 40)
    print("   PADARIA PÃO QUENTE - SISTEMA")
    print("=" * 40)
    print("1 - Cadastrar produto")
    print("2 - Listar estoque")
    print("3 - Registrar venda")
    print("4 - Repor estoque")
    print("5 - Alterar preço")
    print("6 - Buscar produto por nome")
    print("7 - Relatório de vendas da semana")
    print("8 - Produtos com estoque baixo")
    print("9 - Fechamento")
    print("10 - Histórico de operações")
    print("0 - Sair")
    print("=" * 40)


def acao_cadastrar():
    print("\n--- Cadastro de produto ---")
    nome = ler_texto("Nome: ")
    categoria = input("Categoria (Enter para 'Sem categoria'): ").strip()
    preco = ler_decimal("Preço (R$): ")
    qtd = ler_inteiro("Quantidade inicial: ")

    resultado = estoque.cadastrar_produto(nome, categoria, preco, qtd)
    print(resultado)
    if resultado.startswith("OK:"):
        registrar_operacao(f"Cadastro: {nome}")


def acao_registrar_venda():
    print("\n--- Registro de venda ---")
    codigo = ler_inteiro("Código do produto: ")
    prod = estoque.buscar_por_codigo(codigo)
    if prod is None:
        print(f"ERRO: produto de código {codigo} não encontrado.")
        return

    qtd = ler_inteiro("Quantidade vendida: ")
    dia_usuario = ler_inteiro("Dia (1-Seg 2-Ter 3-Qua 4-Qui 5-Sex 6-Sáb 7-Dom): ")

    # Converte 1..7 para 0..6 usado em vendas.py
    if vendas.registrar_venda(prod, qtd, dia_usuario - 1):
        total = qtd * prod.preco
        dia_str = relatorio.DIAS_CURTOS[dia_usuario - 1]
        registrar_operacao(f"Venda: {qtd} x {prod.nome} ({dia_str}) = {relatorio.formatar_moeda(total)}")


def acao_repor_estoque():
    print("\n--- Reposição de estoque ---")
    codigo = ler_inteiro("Código do produto: ")
    qtd = ler_inteiro("Quantidade a adicionar: ")

    resultado = estoque.repor_estoque(codigo, qtd)
    print(resultado)
    if resultado.startswith("OK:"):
        prod = estoque.buscar_por_codigo(codigo)
        registrar_operacao(f"Reposição: +{qtd} x {prod.nome}")


def acao_alterar_preco():
    print("\n--- Alteração de preço ---")
    codigo = ler_inteiro("Código do produto: ")
    novo_preco = ler_decimal("Novo preço (R$): ")

    resultado = estoque.alterar_preco(codigo, novo_preco)
    print(resultado)
    if resultado.startswith("OK:"):
        prod = estoque.buscar_por_codigo(codigo)
        registrar_operacao(f"Preço: {prod.nome} alterado para {relatorio.formatar_moeda(novo_preco)}")


def acao_buscar_produto():
    print("\n--- Buscar produto ---")
    trecho = ler_texto("Digite parte do nome: ")
    encontrados = estoque.buscar_por_nome(trecho)
    relatorio.imprimir_resultado_busca(encontrados, trecho)


def main():
    carregar_dados_iniciais()
    print("\nDados iniciais carregados com sucesso!")

    while True:
        mostrar_menu()
        opcao = ler_inteiro("Escolha uma opção: ")

        if opcao == 1:
            acao_cadastrar()
        elif opcao == 2:
            relatorio.imprimir_estoque()
        elif opcao == 3:
            acao_registrar_venda()
        elif opcao == 4:
            acao_repor_estoque()
        elif opcao == 5:
            acao_alterar_preco()
        elif opcao == 6:
            acao_buscar_produto()
        elif opcao == 7:
            relatorio.imprimir_vendas_da_semana()
        elif opcao == 8:
            relatorio.imprimir_estoque_baixo()
        elif opcao == 9:
            relatorio.imprimir_fechamento(historico_geral)
        elif opcao == 10:
            relatorio.imprimir_historico(historico_geral)
        elif opcao == 0:
            relatorio.imprimir_fechamento(historico_geral)
            print("\nEncerrando o sistema. Até logo!")
            break
        else:
            print("Opção inválida. Digite um número de 0 a 10.")


if __name__ == "__main__":
    main()
