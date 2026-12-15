class Deque:
    def __init__(self):
        self._data = [None] * 4
        self._head = 0
        self._size = 0

    @property
    def capacity(self):
        return len(self._data)

    def is_empty(self):
        return self._size == 0

    def __len__(self):
        return self._size

    def _grow(self):
        old_cap = len(self._data)
        bigger = [None] * (2 * old_cap)
        for i in range(self._size):
            bigger[i] = self._data[(self._head + i) % old_cap]
        self._data = bigger
        self._head = 0

    def push_back(self, item):
        if self._size == len(self._data):
            self._grow()
        idx = (self._head + self._size) % len(self._data)
        self._data[idx] = item
        self._size += 1

    def push_front(self, item):
        if self._size == len(self._data):
            self._grow()
        self._head = (self._head - 1) % len(self._data)
        self._data[self._head] = item
        self._size += 1

    def front(self):
        if self._size == 0:
            raise IndexError("deque is empty")
        return self._data[self._head]

    def back(self):
        if self._size == 0:
            raise IndexError("deque is empty")
        return self._data[(self._head + self._size - 1) % len(self._data)]

    def pop_front(self):
        item = self.front()
        self._data[self._head] = None
        self._head = (self._head + 1) % len(self._data)
        self._size -= 1
        return item

    def pop_back(self):
        if self._size == 0:
            raise IndexError("deque is empty")
        idx = (self._head + self._size - 1) % len(self._data)
        item = self._data[idx]
        self._data[idx] = None
        self._size -= 1
        return item
