class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            return None
        return self._items.pop()

    def is_empty(self):
        return len(self._items) == 0


class Queue:
    def __init__(self):
        self._items = []

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if not self._items:
            return None
        return self._items.pop(0)

    def is_empty(self):
        return len(self._items) == 0


class TreeNode:
    def __init__(self, label):
        self.label = label
        self.children = []

    def add_child(self, child_node):
        self.children.append(child_node)

def tree_dfs():
    A = TreeNode("A")
    B = TreeNode("B")
    C = TreeNode("C")
    D = TreeNode("D")
    E = TreeNode("E")
    F = TreeNode("F")
    G = TreeNode("G")
    H = TreeNode("H")
    I = TreeNode("I")

    A.add_child(B)
    A.add_child(C)
    A.add_child(D)
    B.add_child(E)
    B.add_child(F)
    C.add_child(G)
    D.add_child(H)
    D.add_child(I)

    stack = Stack()
    stack.push(A)

    visit_order = []

    while not stack.is_empty():
        node = stack.pop()
        print(node.label)
        visit_order.append(node.label)

        for child in reversed(node.children):
            stack.push(child)
    return visit_order

def tree_bfs():
    A = TreeNode("A")
    B = TreeNode("B")
    C = TreeNode("C")
    D = TreeNode("D")
    E = TreeNode("E")
    F = TreeNode("F")
    G = TreeNode("G")
    H = TreeNode("H")
    I = TreeNode("I")

    A.add_child(B)
    A.add_child(C)
    A.add_child(D)
    B.add_child(E)
    B.add_child(F)
    C.add_child(G)
    D.add_child(H)
    D.add_child(I)

    queue = Queue()
    queue.enqueue(A)

    visit_order = []

    while not queue.is_empty():
        node = queue.dequeue()
        print(node.label)
        visit_order.append(node.label)

        for child in node.children:
            queue.enqueue(child)
    return visit_order


if __name__ == "__main__":
    tree_bfs()
