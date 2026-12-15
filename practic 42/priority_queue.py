class PriorityQueue:
    def __init__(self):
        self._items = []

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)

    def push(self, item, priority):
        self._items.append((priority, item))

    def _best_index(self):
        if not self._items:
            raise IndexError("priority queue is empty")
        best_idx = 0
        best_priority = self._items[0][0]
        for i in range(1, len(self._items)):
            if self._items[i][0] < best_priority:
                best_priority = self._items[i][0]
                best_idx = i
        return best_idx

    def peek(self):
        return self._items[self._best_index()][1]

    def pop(self):
        idx = self._best_index()
        return self._items.pop(idx)[1]
