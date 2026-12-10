from abc import ABC, abstractmethod


class Produto(ABC):
    """Classe abstrata base que define o contrato para qualquer produto da loja."""

    def __init__(self, codigo: str, nome: str, preco_base: float):
        """Inicializa os atributos comuns de um produto."""
        self.codigo = codigo
        self.nome = nome
        self.preco_base = preco_base

    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O código do produto não pode ser vazio.")
        self._codigo = valor.strip().upper()

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        if not isinstance(valor, str) or len(valor.strip()) < 2:
            raise ValueError("O nome do produto deve ter pelo menos 2 caracteres.")
        self._nome = valor.strip()

    @property
    def preco_base(self) -> float:
        return self._preco_base

    @preco_base.setter
    def preco_base(self, valor: float) -> None:
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError("O preço base deve ser maior que zero.")
        self._preco_base = float(valor)

    @abstractmethod
    def calcular_preco_final(self) -> float:
        """Calcula o preço final do produto aplicando regras específicas da subclasse."""
        pass

    def __str__(self) -> str:
        return f"[{self.codigo}] {self.nome} - Base: R$ {self.preco_base:.2f}"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(codigo='{self.codigo}', nome='{self.nome}', preco_base={self.preco_base})"

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Produto):
            return False
        return self.codigo == outro.codigo

    def __lt__(self, outro: "Produto") -> bool:
        if not isinstance(outro, Produto):
            return NotImplemented
        return self.calcular_preco_final() < outro.calcular_preco_final()


class ProdutoFisico(Produto):
    """Representa um produto físico que possui peso e custo de frete."""

    def __init__(self, codigo: str, nome: str, preco_base: float, peso_kg: float):
        super().__init__(codigo, nome, preco_base)
        self.peso_kg = peso_kg

    @property
    def peso_kg(self) -> float:
        return self._peso_kg

    @peso_kg.setter
    def peso_kg(self, valor: float) -> None:
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError("O peso do produto deve ser maior que 0 kg.")
        self._peso_kg = float(valor)

    def calcular_preco_final(self) -> float:
        """Preço final inclui frete fixo de R$ 15,00 + R$ 5,00 por kg."""
        frete = 15.0 + (self.peso_kg * 5.0)
        return self.preco_base + frete

    def __str__(self) -> str:
        return (
            f"[FÍSICO | {self.codigo}] {self.nome} ({self.peso_kg}kg) - "
            f"Final: R$ {self.calcular_preco_final():.2f}"
        )


class ProdutoDigital(Produto):
    """Representa um produto digital (software, e-book, jogo) entregue por download."""

    def __init__(self, codigo: str, nome: str, preco_base: float, tamanho_mb: float):
        super().__init__(codigo, nome, preco_base)
        self.tamanho_mb = tamanho_mb

    @property
    def tamanho_mb(self) -> float:
        return self._tamanho_mb

    @tamanho_mb.setter
    def tamanho_mb(self, valor: float) -> None:
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError("O tamanho do arquivo deve ser maior que 0 MB.")
        self._tamanho_mb = float(valor)

    def calcular_preco_final(self) -> float:
        """Produtos digitais têm desconto promocional de 10% sobre o preço base."""
        return self.preco_base * 0.90

    def __str__(self) -> str:
        return (
            f"[DIGITAL | {self.codigo}] {self.nome} ({self.tamanho_mb}MB) - "
            f"Final: R$ {self.calcular_preco_final():.2f}"
        )