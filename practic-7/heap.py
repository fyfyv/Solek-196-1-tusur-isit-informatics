class MinHeap:
    def __init__(self):
        self.items = []

    def __len__(self):
        return len(self.items)

    def peek(self):
        if not self.items:
            return None
        return self.items[0]

    def push(self, value):
        self.items.append(value)
        self._sift_up(len(self.items) - 1)

    def pop(self):
        if not self.items:
            return None

        minimum = self.items[0]
        last = self.items.pop()
        if self.items:
            self.items[0] = last
            self._sift_down(0)
        return minimum

    def _sift_up(self, idx):
        while idx > 0:
            parent = (idx - 1) // 2
            if self.items[idx] < self._data_or_item(parent):
                self.items[idx], self.items[parent] = self.items[parent], self.items[idx]
                idx = parent
            else:
                break

    def _data_or_item(self, idx):
        return self.items[idx]

    def _sift_down(self, idx):
        n = len(self.items)
        while True:
            left = 2 * idx + 1
            right = 2 * idx + 2
            smallest = idx

            if left < n and self.items[left] < self.items[smallest]:
                smallest = left
            if right < n and self.items[right] < self.items[smallest]:
                smallest = right

            if smallest != idx:
                self.items[idx], self.items[smallest] = self.items[smallest], self.items[idx]
                idx = smallest
            else:
                break
