# Lab Assignment #4: Generic Programming (Sorting & Graphs)

## Domain Description
Lab 4 focuses on Generic Programming in Python. The project consists of two mandatory parts: a generic sorting module that handles any data type (built-in or custom), and a generic graph container implemented using Wirth's structure. It demonstrates the use of Python's `typing` module (TypeVar, Generic) to enforce type safety, custom iterators, and complex data structure manipulation.

## Task 1: Sorting (Variant 11)
The system implements generic sorting functions that work on arrays/lists and custom objects. The comparison logic is passed as a callable (lambda), allowing sorting by any attribute.

### Algorithms Implemented:
1. **In-place Merge Sort**:
   - A divide-and-conquer algorithm that sorts the list in-place without allocating new memory for left/right sub-arrays.
   - *Complexity:* \(O(n \log n)\) time, \(O(1)\) space (excluding the recursion stack).
2. **Bogosort**:
   - A highly inefficient sorting algorithm that randomly shuffles the array until it happens to be sorted.
   - *Complexity:* \(O(n \times n!)\) average time. Included for educational purposes to contrast with efficient algorithms.

## Task 2: Graphs (Variant 11)
The system implements a generic container for an **Undirected Graph** using **Wirth's Structure** (an array of vertices, where each vertex points to a singly linked list of adjacent vertices).

### Container Features:
- **Generic Type Parameter (`T`)**: The graph can store any type of value (e.g., `WirthGraph[str]`, `WirthGraph[int]`).
- **Default Constructor**: Creates an empty graph.
- **Deep Copy**: The `copy()` method creates an independent clone of the graph.
- **Emptiness Check**: `empty()` and `clear()` methods.
- **Comparison Operations**: `==`, `!=` (compares vertex and edge counts and connections).
- **Graph Operations**:
  - `add_vertex(v)`, `add_edge(u, v)`
  - `vertex_count()`, `edge_count()`
  - `degree(v)` (number of incident edges)

### Iterators Implemented:
1. **Bidirectional Vertex Iterator**: `__iter__` and `__reversed__` to traverse all vertices.
2. **Bidirectional Edge Iterator**: `edges()` and `edges_reverse()` to traverse all unique edges.
3. **Bidirectional Incident Edge Iterator**: `incident_edges(u)` and `incident_edges_reverse(u)` to traverse edges attached to a specific vertex.
4. **Bidirectional Adjacent Vertex Iterator**: `adjacent_vertices(u)` and `adjacent_vertices_reverse(u)` to traverse neighbors of a specific vertex.
5. **Forward-Only Iterator (Variant 11 Requirement)**: `adjacent_vertices_forward(u)`. Because Wirth's structure uses a singly linked list for adjacency, this iterator explicitly demonstrates a single-direction traversal.
6. **Const (Read-Only) Variants**: Python iterators naturally act as const iterators because they `yield` values without allowing modification of the underlying structure.

## Exceptions
- `ValueError`: Raised when attempting to add an edge between vertices that do not exist in the graph.

## CLI Interface
The system includes a fully functional Command-Line Interface (`src/main.py`) that demonstrates the domain's logic:
1. **Test In-place Merge Sort (Ints)**: Sorts an array of integers.
2. **Test Bogosort (Ints)**: Demonstrates the random shuffle sort.
3. **Test Custom Object Sort**: Sorts a list of `CustomStudent` objects by their `grade` attribute using a lambda comparator.
4. **Test Wirth Graph**: Demonstrates adding vertices, edges, and traversing the graph using the standard and forward-only iterators.

## Testing and Coverage
The project uses `unittest` for automated testing. The test suite (`tests/test_lab4.py`) verifies sorting correctness, generic type handling, graph mutations, and iterator behavior. A `.coveragerc` file is used to isolate core business logic, ensuring the CI/CD pipeline maintains a coverage of **over 90%**.