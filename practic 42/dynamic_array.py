class DynamicArray:
    def __init__(self):
        self._capacity = 4
        self._items = [None] * self._capacity
        self._cur = 0

    @property
    def capacity(self):
        return self._capacity

    def append(self,item):
        if self._cur == self._capacity:
            new_capacity = self._capacity * 2
            new_items = [None] * new_capacity
            for i in range(self._capacity):
                new_items[i] = self._items[i]
            self._capacity = new_capacity
            self._items = new_items
        self._items[self._cur] = item
        self._cur += 1

    def pop(self):
        if self._cur == 0:
            raise IndexError("void list")
        else:
            self._cur -= 1
            temp = self._items[self._cur]
            self._items[self._cur] = None
            return temp

    def __getitem__(self, index):
        if index < 0 or index >= self._cur:
            raise IndexError("out of range")
        return self._items[index]

    def __setitem__(self, index, value):
        if index < 0 or index >= self._cur:
            raise IndexError("index out of range")
        self._items[index] = value

    def __len__(self):
        return self._cur
