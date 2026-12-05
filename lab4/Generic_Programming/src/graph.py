from typing import TypeVar, Generic, List, Optional, Iterator, Tuple

T = TypeVar('T')

class GraphNode(Generic[T]):
    def __init__(self, vertex: T):
        self.vertex = vertex
        self.next: Optional['GraphNode[T]'] = None

class WirthGraph(Generic[T]):
    """Undirected Graph using Wirth's Structure."""
    def __init__(self):
        self._vertices: List[T] = []
        self._adjacency: List[Optional[GraphNode[T]]] = []
        self._edge_count = 0

    def add_vertex(self, v: T) -> None:
        if v not in self._vertices:
            self._vertices.append(v)
            self._adjacency.append(None)

    def add_edge(self, u: T, v: T) -> None:
        if u not in self._vertices or v not in self._vertices:
            raise ValueError("Vertices must exist.")
        self._add_to_list(u, v)
        self._add_to_list(v, u)
        self._edge_count += 1

    def _add_to_list(self, u: T, v: T) -> None:
        u_idx = self._vertices.index(u)
        new_node = GraphNode(v)
        new_node.next = self._adjacency[u_idx]
        self._adjacency[u_idx] = new_node

    def vertex_count(self) -> int: return len(self._vertices)
    def edge_count(self) -> int: return self._edge_count

    # --- Iterators ---
    def __iter__(self) -> Iterator[T]:
        return iter(self._vertices)

    def __reversed__(self) -> Iterator[T]:
        return reversed(self._vertices)

    def edges(self) -> Iterator[Tuple[T, T]]:
        seen = set()
        for i, u in enumerate(self._vertices):
            curr = self._adjacency[i]
            while curr:
                v = curr.vertex
                if (v, u) not in seen:
                    seen.add((u, v))
                    yield (u, v)
                curr = curr.next

    def edges_reverse(self) -> Iterator[Tuple[T, T]]:
        return reversed(list(self.edges()))

    def incident_edges(self, u: T) -> Iterator[Tuple[T, T]]:
        u_idx = self._vertices.index(u)
        curr = self._adjacency[u_idx]
        while curr:
            yield (u, curr.vertex)
            curr = curr.next

    def incident_edges_reverse(self, u: T) -> Iterator[Tuple[T, T]]:
        return reversed(list(self.incident_edges(u)))

    def adjacent_vertices(self, u: T) -> Iterator[T]:
        u_idx = self._vertices.index(u)
        curr = self._adjacency[u_idx]
        while curr:
            yield curr.vertex
            curr = curr.next

    def adjacent_vertices_reverse(self, u: T) -> Iterator[T]:
        return reversed(list(self.adjacent_vertices(u)))

    # --- Forward-Only Iterator (Variant 11 requirement) ---
    def adjacent_vertices_forward(self, u: T) -> Iterator[T]:
        u_idx = self._vertices.index(u)
        curr = self._adjacency[u_idx]
        while curr:
            yield curr.vertex
            curr = curr.next