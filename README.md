# Queue — Implementação de Fila em Python

Implementação de uma fila FIFO (First In, First Out) em Python puro, sem uso de `collections.deque`, desenvolvida como atividade prática da disciplina de Estruturas de Dados.

## Estrutura do repositório

```
queue-trabalho/
├── queue.py        # Implementação da classe Queue
├── test_queue.py   # Testes manuais cobrindo casos normais e de erro
└── README.md       # Este arquivo
```

## Como executar

Pré-requisito: Python 3.6 ou superior instalado.

**1. Clone o repositório:**
```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

**2. Execute os testes:**
```bash
python3 test_queue.py
```

A saída esperada é a confirmação de 10 testes executados com sucesso.

## Exemplos de uso

```python
from queue import Queue

# Fila ilimitada
q = Queue()
q.enqueue("primeiro")
q.enqueue("segundo")
q.enqueue("terceiro")

print(q.peek())     # primeiro (sem remover)
print(q.dequeue())  # primeiro (remove)
print(q.size())     # 2

# Fila com tamanho máximo
q2 = Queue(max_size=2)
q2.enqueue("a")
q2.enqueue("b")
print(q2.is_full())  # True

q2.enqueue("c")  # Lança OverflowError
```

## Métodos disponíveis

| Método | Descrição |
|---|---|
| `enqueue(item)` | Adiciona item ao final da fila |
| `dequeue()` | Remove e retorna o primeiro item |
| `peek()` | Retorna o primeiro item sem remover |
| `is_empty()` | Retorna `True` se a fila estiver vazia |
| `is_full()` | Retorna `True` se a fila estiver cheia |
| `size()` | Retorna a quantidade de elementos |
| `clear()` | Esvazia a fila |

## Tratamento de erros

- `dequeue()` em fila vazia → lança `IndexError`
- `peek()` em fila vazia → lança `IndexError`
- `enqueue()` em fila cheia → lança `OverflowError`
