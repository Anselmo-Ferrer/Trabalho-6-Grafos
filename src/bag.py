class _Node:

    def __init__(self, item, next_node):
        self.item = item
        self.next = next_node


class Bag:

    def __init__(self):
        self.first = None
        self.n = 0

    def __iter__(self):
        current = self.first
        while current is not None:
            yield current.item
            current = current.next

    def __str__(self):
        return " ".join(str(i) for i in self)

    def size(self):
        return self.n

    def is_empty(self):
        return self.first is None

    def add(self, item):
        old_first = self.first
        self.first = _Node(item, old_first)
        self.n += 1
