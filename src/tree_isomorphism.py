from collections import deque


class TreeIsomorphism:

    def __init__(self, graph):
        if graph is None:
            raise ValueError("graph nao pode ser nulo")
        self.graph = graph
        self._is_tree = None
        self._validation_message = None
        self._centers = None
        self._canonical_encoding = None
        self._validate()

    def _validate(self):
        g = self.graph
        V = g.V
        E = g.E

        for v in range(V):
            for w in g.adj[v]:
                if w == v:
                    self._is_tree = False
                    self._validation_message = (
                        f"Entrada invalida: vertice {v} possui auto-laco (self-loop)."
                    )
                    return

        if E != V - 1:
            self._is_tree = False
            self._validation_message = (
                f"Entrada invalida: grafo com {V} vertices possui {E} arestas "
                f"(uma arvore requer exatamente {V - 1} arestas)."
            )
            return

        visited = [False] * V
        queue = deque([0])
        visited[0] = True
        count = 1
        while queue:
            u = queue.popleft()
            for w in g.adj[u]:
                if not visited[w]:
                    visited[w] = True
                    count += 1
                    queue.append(w)

        if count != V:
            self._is_tree = False
            self._validation_message = (
                f"Entrada invalida: grafo nao e conexo "
                f"({count} de {V} vertices alcancados a partir do vertice 0)."
            )
            return

        self._is_tree = True
        self._validation_message = (
            f"Entrada valida: grafo com {V} vertices e {E} arestas representa uma arvore."
        )

    def is_tree(self):
        return self._is_tree

    def get_validation_message(self):
        return self._validation_message

    def get_centers(self):
        if not self._is_tree:
            return []
        if self._centers is not None:
            return self._centers

        g = self.graph
        V = g.V
        degrees = [g.degree(v) for v in range(V)]

        leaves = [v for v in range(V) if degrees[v] <= 1]
        processed = len(leaves)

        while processed < V:
            new_leaves = []
            for u in leaves:
                for v in g.adj[u]:
                    degrees[v] -= 1
                    if degrees[v] == 1:
                        new_leaves.append(v)
            processed += len(new_leaves)
            leaves = new_leaves

        self._centers = leaves
        return self._centers

    def _encode(self, v, parent):
        children_codes = []
        for w in self.graph.adj[v]:
            if w != parent:
                children_codes.append(self._encode(w, v))
        children_codes.sort()
        return "(" + "".join(children_codes) + ")"

    def get_canonical_encoding(self):
        if not self._is_tree:
            return None
        if self._canonical_encoding is not None:
            return self._canonical_encoding

        centers = self.get_centers()

        if len(centers) == 1:
            self._canonical_encoding = self._encode(centers[0], -1)
        else:
            # Dois centros: computar o encoding enraizado em cada um e
            # tomar o lexicograficamente menor para garantir resultado
            # canonico independente da ordem de leitura das arestas.
            c1, c2 = centers[0], centers[1]
            code1 = self._encode(c1, -1)
            code2 = self._encode(c2, -1)
            self._canonical_encoding = min(code1, code2)

        return self._canonical_encoding
