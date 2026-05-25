from queue import Queue


# --- Testes de casos normais ---

def test_fila_vazia_ao_criar():
    q = Queue()
    assert q.is_empty() == True
    assert q.size() == 0
    print("OK - Fila começa vazia ao ser criada")


def test_enqueue_e_size():
    q = Queue()
    q.enqueue("primeiro")
    q.enqueue("segundo")
    q.enqueue("terceiro")
    assert q.size() == 3
    assert q.is_empty() == False
    print("OK - enqueue adiciona elementos e size retorna o total correto")


def test_dequeue_ordem_fifo():
    q = Queue()
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    assert q.dequeue() == 10
    assert q.dequeue() == 20
    assert q.dequeue() == 30
    print("OK - dequeue respeita a ordem FIFO (primeiro a entrar, primeiro a sair)")


def test_peek_nao_remove():
    q = Queue()
    q.enqueue("unico")
    resultado = q.peek()
    assert resultado == "unico"
    assert q.size() == 1  # elemento ainda deve estar lá
    print("OK - peek retorna o primeiro elemento sem removê-lo")


def test_clear_esvazia_fila():
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    q.clear()
    assert q.is_empty() == True
    assert q.size() == 0
    print("OK - clear esvazia a fila completamente")


def test_fila_com_max_size():
    q = Queue(max_size=2)
    q.enqueue("a")
    q.enqueue("b")
    assert q.is_full() == True
    print("OK - is_full retorna True quando a fila atinge o limite")


def test_fila_ilimitada_nunca_cheia():
    q = Queue()
    for i in range(1000):
        q.enqueue(i)
    assert q.is_full() == False
    assert q.size() == 1000
    print("OK - Fila sem max_size nunca é considerada cheia")


# --- Testes de tratamento de erros ---

def test_dequeue_em_fila_vazia_lanca_excecao():
    q = Queue()
    try:
        q.dequeue()
        print("FALHOU - Deveria ter lançado IndexError")
    except IndexError as e:
        print(f"OK - dequeue em fila vazia lança IndexError: '{e}'")


def test_peek_em_fila_vazia_lanca_excecao():
    q = Queue()
    try:
        q.peek()
        print("FALHOU - Deveria ter lançado IndexError")
    except IndexError as e:
        print(f"OK - peek em fila vazia lança IndexError: '{e}'")


def test_enqueue_em_fila_cheia_lanca_excecao():
    q = Queue(max_size=1)
    q.enqueue("cheio")
    try:
        q.enqueue("overflow")
        print("FALHOU - Deveria ter lançado OverflowError")
    except OverflowError as e:
        print(f"OK - enqueue em fila cheia lança OverflowError: '{e}'")


# --- Executar todos os testes ---

if __name__ == "__main__":
    print("=" * 55)
    print("Executando testes da classe Queue")
    print("=" * 55)

    testes = [
        test_fila_vazia_ao_criar,
        test_enqueue_e_size,
        test_dequeue_ordem_fifo,
        test_peek_nao_remove,
        test_clear_esvazia_fila,
        test_fila_com_max_size,
        test_fila_ilimitada_nunca_cheia,
        test_dequeue_em_fila_vazia_lanca_excecao,
        test_peek_em_fila_vazia_lanca_excecao,
        test_enqueue_em_fila_cheia_lanca_excecao,
    ]

    for teste in testes:
        teste()

    print("=" * 55)
    print(f"Total: {len(testes)} testes executados com sucesso!")
    print("=" * 55)
