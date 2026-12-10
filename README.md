# TechStore — Sistema de Loja em Python (POO)

Projeto desenvolvido para o **Desafio da Sprint 6** de Programação Orientada a Objetos em Python. O sistema simula o funcionamento básico de uma loja de tecnologia, gerenciando clientes, produtos (físicos e digitais) e pedidos.

## Estrutura dos Arquivos

```text
├── models/
│   ├── __init__.py      # Importações do pacote
│   ├── cliente.py       # Classe Cliente
│   ├── produto.py       # Classe abstrata Produto + ProdutoFisico e ProdutoDigital
│   └── pedido.py        # Classe Pedido
├── main.py              # Testes, instâncias e demonstração no terminal
└── README.md


```

## Diagrama de Classes

```mermaid
classDiagram
    class Cliente {
        -str _nome
        -str _email
        +nome() str
        +email() str
        +__str__() str
        +__repr__() str
        +__eq__(outro) bool
    }

    class Produto {
        <<abstract>>
        -str _codigo
        -str _nome
        -float _preco_base
        +codigo() str
        +nome() str
        +preco_base() float
        +calcular_preco_final()* float
        +__str__() str
        +__repr__() str
        +__eq__(outro) bool
        +__lt__(outro) bool
    }

    class ProdutoFisico {
        -float _peso_kg
        +peso_kg() float
        +calcular_preco_final() float
        +__str__() str
    }

    class ProdutoDigital {
        -float _tamanho_mb
        +tamanho_mb() float
        +calcular_preco_final() float
        +__str__() str
    }

    class Pedido {
        -int _numero
        -Cliente _cliente
        -list~Produto~ _itens
        +numero() int
        +cliente() Cliente
        +itens() list~Produto~
        +adicionar_item(produto) None
        +calcular_total() float
        +__str__() str
        +__repr__() str
        +__eq__(outro) bool
    }

    Produto <|-- ProdutoFisico : Herança (é um)
    Produto <|-- ProdutoDigital : Herança (é um)
    Pedido "1" *-- "1" Cliente : Composição (tem um)
    Pedido "1" o-- "*" Produto : Composição (tem vários)

```

## Decisões de Modelagem (Herança vs. Composição)

* **Herança (`Produto` -> `ProdutoFisico` e `ProdutoDigital`):** Usei herança aqui porque existe uma relação direta de **"é um"** — tanto um item físico quanto um digital *são* produtos. A classe `Produto` é abstrata (`ABC`) justamente para não deixar criar um produto genérico sem tipo e para obrigar as classes filhas a implementarem o `calcular_preco_final()`. Nas filhas, usei `super().__init__(...)` para reaproveitar os atributos básicos sem repetir código.
* **Composição (`Pedido`):** Um pedido não *é* um cliente nem um produto, ele **"tem um"** cliente e **"tem uma"** lista de produtos. Por isso usei composição. Na hora de fechar o valor total, o pedido só chama `calcular_preco_final()` de cada item da lista, sem precisar saber se o produto é físico ou digital (polimorfismo). No construtor, passei `itens=None` como padrão para evitar bugs com listas mutáveis.

## Validações com `@property`

Para impedir que algum objeto seja criado ou alterado com dados errados, protegi os atributos com `_` e criei validações nos *setters*:

* **Cliente:** `nome` exige pelo menos 3 letras; `email` valida o formato com regex (`nome@dominio.com`) e salva em minúsculo.
* **Produto:** `codigo` não pode ser vazio (salva em maiúsculo); `nome` precisa ter no mínimo 2 caracteres; `preco_base` tem que ser maior que zero.
* **ProdutoFisico / ProdutoDigital:** `peso_kg` e `tamanho_mb` também não aceitam valores menores ou iguais a zero.
* **Pedido:** `numero` precisa ser um inteiro positivo; `cliente` só aceita uma instância real da classe `Cliente`; e a *property* `itens` devolve uma cópia da lista (`list(self._itens)`) para ninguém alterar a lista interna por fora.

## Polimorfismo e Métodos Especiais

* **Polimorfismo (`calcular_preco_final`):** No `ProdutoFisico`, o método soma o frete baseado no peso (`R$ 15,00 + R$ 5,00 por kg`). No `ProdutoDigital`, aplica 10% de desconto por não ter entrega física.
* **Métodos Dunder:**
  * `__init__` e `__str__` em todas as classes para inicializar e exibir os dados de forma legível.
  * `__repr__` para mostrar a estrutura técnica do objeto.
  * `__eq__` para comparar objetos pelo identificador (`email` no cliente, `codigo` no produto e `numero` no pedido).
  * `__lt__` nos produtos para permitir ordenar listas mistas por preço usando `sorted()`.

## Exemplos de Uso

### No código
```python
from models import Cliente, ProdutoFisico, ProdutoDigital, Pedido

cliente = Cliente("Larissa Correa", "larissa.dev@email.com")
teclado = ProdutoFisico("HW01", "Teclado Mecânico RGB", 350.00, peso_kg=1.2)
ebook = ProdutoDigital("SW02", "E-book Arquitetura Limpa", 80.00, tamanho_mb=15.5)

pedido = Pedido(101, cliente, [teclado, ebook])
print(pedido)
```

### Rodando o projeto no terminal
É necessário ter o **Python 3.10+** instalado. Na raiz do projeto, execute:

```bash
python main.py
```

Saída gerada pelos testes em `main.py` (incluindo o bloqueio de entradas inválidas via `try/except`):

```text
--- 1. DEMONSTRAÇÃO DE POLIMORFISMO ---
Teclado Mecânico RGB             | Base: R$  350.00 | Final: R$  371.00
Mouse Gamer Sem Fio              | Base: R$  220.00 | Final: R$  236.50
Monitor 27 Polegadas             | Base: R$ 1400.00 | Final: R$ 1442.50
Licença Antivírus Pro (1 Ano)    | Base: R$  120.00 | Final: R$  108.00
E-book Arquitetura Limpa         | Base: R$   80.00 | Final: R$   72.00
Curso Completo de Python         | Base: R$  200.00 | Final: R$  180.00

--- 3. TESTES DE VALIDAÇÃO E EXCEÇÕES (try/except) ---
[BLOQUEADO COM SUCESSO] Cliente com e-mail inválido -> E-mail inválido: 'email-sem-arroba'. Use o formato nome@dominio.com.
[BLOQUEADO COM SUCESSO] Produto com preço negativo -> O preço base deve ser maior que zero.
[BLOQUEADO COM SUCESSO] Produto físico com peso zero -> O peso do produto deve ser maior que 0 kg.
[BLOQUEADO COM SUCESSO] Produto digital com tamanho negativo -> O tamanho do arquivo deve ser maior que 0 MB.
[BLOQUEADO COM SUCESSO] Pedido com cliente inválido -> O cliente associado deve ser uma instância válida de Cliente.
[BLOQUEADO COM SUCESSO] Alteração de preço negativo via setter -> O preço base deve ser maior que zero.

```
