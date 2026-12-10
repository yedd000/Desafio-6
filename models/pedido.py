from models.cliente import Cliente
from models.produto import Produto


class Pedido:
    """Representa um pedido realizado por um cliente contendo vários produtos (Composição)."""

    def __init__(self, numero: int, cliente: Cliente, itens: list[Produto] | None = None):
        """Inicializa o pedido validando número e cliente."""
        self.numero = numero
        self.cliente = cliente
        self._itens: list[Produto] = []
        if itens:
            for item in itens:
                self.adicionar_item(item)

    @property
    def numero(self) -> int:
        return self._numero

    @numero.setter
    def numero(self, valor: int) -> None:
        if not isinstance(valor, int) or valor <= 0:
            raise ValueError("O número do pedido deve ser um inteiro positivo.")
        self._numero = valor

    @property
    def cliente(self) -> Cliente:
        return self._cliente

    @cliente.setter
    def cliente(self, valor: Cliente) -> None:
        if not isinstance(valor, Cliente):
            raise TypeError("O cliente associado deve ser uma instância válida de Cliente.")
        self._cliente = valor

    @property
    def itens(self) -> list[Produto]:
        """Retorna uma cópia da lista de itens para proteger o encapsulamento."""
        return list(self._itens)

    def adicionar_item(self, produto: Produto) -> None:
        """Adiciona um produto ao pedido."""
        if not isinstance(produto, Produto):
            raise TypeError("Apenas instâncias de Produto podem ser adicionadas ao pedido.")
        self._itens.append(produto)

    def calcular_total(self) -> float:
        """Soma o preço final de todos os itens usando polimorfismo."""
        return sum(item.calcular_preco_final() for item in self._itens)

    def __str__(self) -> str:
        linhas = [
            f"=== Pedido #{self.numero} ===",
            f"{self.cliente}",
            f"Quantidade de itens: {len(self._itens)}",
            "Itens:",
        ]
        for item in self._itens:
            linhas.append(f"  - {item}")
        linhas.append(f"TOTAL DO PEDIDO: R$ {self.calcular_total():.2f}")
        return "\n".join(linhas)

    def __repr__(self) -> str:
        return f"Pedido(numero={self.numero}, cliente={repr(self.cliente)}, itens={len(self._itens)})"

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Pedido):
            return False
        return self.numero == outro.numero