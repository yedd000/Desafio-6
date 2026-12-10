import re


class Cliente:
    """Representa um cliente cadastrado na loja."""

    def __init__(self, nome: str, email: str):
        """Inicializa um cliente validando nome e e-mail."""
        self.nome = nome
        self.email = email

    @property
    def nome(self) -> str:
        """Retorna o nome do cliente."""
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        if not isinstance(valor, str) or len(valor.strip()) < 3:
            raise ValueError("O nome do cliente deve ter pelo menos 3 caracteres.")
        self._nome = valor.strip()

    @property
    def email(self) -> str:
        """Retorna o e-mail do cliente."""
        return self._email

    @email.setter
    def email(self, valor: str) -> None:
        padrao_email = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not isinstance(valor, str) or not re.match(padrao_email, valor.strip()):
            raise ValueError(f"E-mail inválido: '{valor}'. Use o formato nome@dominio.com.")
        self._email = valor.strip().lower()

    def __str__(self) -> str:
        return f"Cliente: {self.nome} ({self.email})"

    def __repr__(self) -> str:
        return f"Cliente(nome='{self.nome}', email='{self.email}')"

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Cliente):
            return False
        return self.email == outro.email