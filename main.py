from models import Cliente, ProdutoFisico, ProdutoDigital, Pedido


def executar_demonstracao() -> None:
    print("=" * 60)
    print("SISTEMA TECHSTORE - DEMONSTRAÇÃO DE POO (SPRINT 6)")
    print("=" * 60)

    # 1. Instanciando Clientes (3 objetos)
    cliente1 = Cliente("Larissa Correa", "larissa.dev@email.com")
    cliente2 = Cliente("Lucas Mendes", "lucas.mendes@email.com")
    cliente3 = Cliente("Mariana Silva", "mariana.silva@email.com")

    # 2. Instanciando Produtos Físicos e Digitais (6 objetos)
    p1 = ProdutoFisico("HW01", "Teclado Mecânico RGB", 350.00, 1.2)
    p2 = ProdutoFisico("HW02", "Mouse Gamer Sem Fio", 220.00, 0.3)
    p3 = ProdutoFisico("HW03", "Monitor 27 Polegadas", 1400.00, 5.5)
    p4 = ProdutoDigital("SW01", "Licença Antivírus Pro (1 Ano)", 120.00, 450.0)
    p5 = ProdutoDigital("SW02", "E-book Arquitetura Limpa", 80.00, 15.5)
    p6 = ProdutoDigital("SW03", "Curso Completo de Python", 200.00, 3200.0)

    # 3. Instanciando Pedidos - Composição (2 objetos)
    # Total: 3 clientes + 6 produtos + 2 pedidos = 11 instâncias!
    pedido1 = Pedido(101, cliente1, [p1, p4, p5])
    pedido2 = Pedido(102, cliente2)
    pedido2.adicionar_item(p2)
    pedido2.adicionar_item(p3)
    pedido2.adicionar_item(p6)

    print("\n--- 1. DEMONSTRAÇÃO DE POLIMORFISMO ---")
    catalogo_misto = [p1, p2, p3, p4, p5, p6]
    for produto in catalogo_misto:
        print(
            f"{produto.nome:<32} | Base: R$ {produto.preco_base:>7.2f} "
            f"| Final: R$ {produto.calcular_preco_final():>7.2f}"
        )

    print("\n--- 2. DEMONSTRAÇÃO DE MÉTODOS ESPECIAIS (__str__, __lt__, __eq__) ---")
    print("Produtos ordenados do mais barato para o mais caro (usando __lt__):")
    for prod in sorted(catalogo_misto):
        print(f"  * {prod}")

    print("\nResumo dos Pedidos (usando __str__):")
    print(pedido1)
    print()
    print(pedido2)

    cliente1_duplicado = Cliente("Larissa C.", "larissa.dev@email.com")
    print(f"\nComparação de clientes com mesmo e-mail (__eq__): {cliente1 == cliente1_duplicado}")
    print(f"Representação técnica (__repr__): {repr(p1)}")

    print("\n--- 3. TESTES DE VALIDAÇÃO E EXCEÇÕES (try/except) ---")
    testes_invalidos = [
        ("Cliente com e-mail inválido", lambda: Cliente("João", "email-sem-arroba")),
        ("Produto com preço negativo", lambda: ProdutoFisico("ER01", "Cabo USB", -50.0, 0.2)),
        ("Produto físico com peso zero", lambda: ProdutoFisico("ER02", "Pendrive", 40.0, 0)),
        ("Produto digital com tamanho negativo", lambda: ProdutoDigital("ER03", "App", 30.0, -10)),
        ("Pedido com cliente inválido", lambda: Pedido(999, "Não sou um cliente")),  # type: ignore
    ]

    for descricao, acao in testes_invalidos:
        try:
            acao()
        except (ValueError, TypeError) as erro:
            print(f"[BLOQUEADO COM SUCESSO] {descricao} -> {erro}")

    # Testando alteração inválida após criação via @property setter
    try:
        p1.preco_base = -100
    except ValueError as erro:
        print(f"[BLOQUEADO COM SUCESSO] Alteração de preço negativo via setter -> {erro}")


if __name__ == "__main__":
    executar_demonstracao()