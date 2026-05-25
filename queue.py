class Queue:
    """
    Implementação de uma fila FIFO (First In, First Out) usando lista Python.

    Atributos:
        _items (list): Lista interna que armazena os elementos da fila.
        _max_size (int ou None): Tamanho máximo da fila. None significa ilimitada.
    """

    def __init__(self, max_size=None):
        """
        Inicializa a fila vazia.

        Args:
            max_size (int, opcional): Tamanho máximo da fila. Padrão é None (ilimitada).
        """
        self._items = []
        self._max_size = max_size

    def enqueue(self, item):
        """
        Adiciona um item ao final da fila.

        Args:
            item: O elemento a ser inserido.

        Raises:
            OverflowError: Se a fila já estiver cheia (quando max_size foi definido).
        """
        if self._max_size is not None and len(self._items) >= self._max_size:
            raise OverflowError(f"A fila está cheia. Capacidade máxima: {self._max_size} elementos.")
        self._items.append(item)

    def dequeue(self):
        """
        Remove e retorna o primeiro item da fila.

        Returns:
            O primeiro elemento da fila.

        Raises:
            IndexError: Se a fila estiver vazia.
        """
        if self.is_empty():
            raise IndexError("Não é possível remover elemento de uma fila vazia.")
        return self._items.pop(0)

    def peek(self):
        """
        Retorna o primeiro item da fila sem removê-lo.

        Returns:
            O primeiro elemento da fila.

        Raises:
            IndexError: Se a fila estiver vazia.
        """
        if self.is_empty():
            raise IndexError("Não é possível visualizar elemento de uma fila vazia.")
        return self._items[0]

    def is_empty(self):
        """
        Verifica se a fila está vazia.

        Returns:
            bool: True se a fila não tiver elementos, False caso contrário.
        """
        return len(self._items) == 0

    def is_full(self):
        """
        Verifica se a fila atingiu sua capacidade máxima.

        Returns:
            bool: True se a fila estiver cheia, False caso contrário.
              Sempre retorna False se max_size não foi definido.
        """
        if self._max_size is None:
            return False
        return len(self._items) >= self._max_size

    def size(self):
        """
        Retorna a quantidade de elementos atualmente na fila.

        Returns:
            int: Número de elementos na fila.
        """
        return len(self._items)

    def clear(self):
        """
        Remove todos os elementos da fila, deixando-a vazia.
        """
        self._items = []

    def __repr__(self):
        return f"Queue(items={self._items}, max_size={self._max_size})"
