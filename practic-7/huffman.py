import heapq


def huffman_codes(text):
    if not text:
        return {}

    counts = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1

    heap = []
    uid = 0
    for ch, freq in counts.items():
        # [частота, символ, левый, правый]
        heapq.heappush(heap, (freq, uid, [freq, ch, None, None]))
        uid += 1

    if len(heap) == 1:
        only_char = heap[0][2][1]
        return {only_char: "0"}

    while len(heap) > 1:
        _, _, left = heapq.heappop(heap)
        _, _, right = heapq.heappop(heap)
        total = left[0] + right[0]
        heapq.heappush(heap, (total, uid, [total, None, left, right]))
        uid += 1

    root = heap[0][2]
    codes = {}

    def walk(node, path):
        if node[1] is not None:
            codes[node[1]] = path
            return
        walk(node[2], path + "0")
        walk(node[3], path + "1")

    walk(root, "")
    return codes
