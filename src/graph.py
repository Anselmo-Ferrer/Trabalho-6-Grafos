from bag import Bag


class Graph:

    def __init__(self, v):
        self.V = v
        self.E = 0
        self.adj = [Bag() for _ in range(self.V)]

    @classmethod
    def from_file(cls, filename):
        with open(filename) as f:
            v = int(f.readline())
            e = int(f.readline())
            g = cls(v)
            for _ in range(e):
                parts = f.readline().split()
                g.add_edge(int(parts[0]), int(parts[1]))
        return g

    def add_edge(self, v, w):
        self.adj[v].add(w)
        self.adj[w].add(v)
        self.E += 1

    def degree(self, v):
        return self.adj[v].size()

    def __str__(self):
        lines = [f"{self.V} vertices, {self.E} arestas"]
        for v in range(self.V):
            neighbors = " ".join(str(w) for w in self.adj[v])
            lines.append(f"{v}: {neighbors}")
        return "\n".join(lines)
