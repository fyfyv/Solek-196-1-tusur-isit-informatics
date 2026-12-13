class Node:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def build_balanced_bst(sorted_list):
    if not sorted_list:
        return None

    mid = len(sorted_list) // 2
    root = Node(sorted_list[mid])
    root.left = build_balanced_bst(sorted_list[:mid])
    root.right = build_balanced_bst(sorted_list[mid + 1 :])
    return root
