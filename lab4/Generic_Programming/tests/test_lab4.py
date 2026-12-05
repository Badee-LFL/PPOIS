import unittest
from src.sorting import in_place_merge_sort, bogosort, is_sorted
from src.graph import WirthGraph

class TestSorting(unittest.TestCase):
    def test_merge_sort(self):
        arr = [4, 2, 7, 1]
        in_place_merge_sort(arr)
        self.assertEqual(arr, [1, 2, 4, 7])

    def test_bogosort(self):
        arr = [3, 1, 2]
        bogosort(arr)
        self.assertEqual(arr, [1, 2, 3])

    def test_is_sorted(self):
        self.assertTrue(is_sorted([1, 2, 3]))
        self.assertFalse(is_sorted([3, 1, 2]))

class TestWirthGraph(unittest.TestCase):
    def setUp(self):
        self.g = WirthGraph[str]()
        self.g.add_vertex("A")
        self.g.add_vertex("B")
        self.g.add_vertex("C")
        self.g.add_edge("A", "B")
        self.g.add_edge("B", "C")

    def test_vertices_and_edges(self):
        self.assertEqual(self.g.vertex_count(), 3)
        self.assertEqual(self.g.edge_count(), 2)
        
        # Test standard vertex iterator
        self.assertEqual(list(self.g), ["A", "B", "C"])
        # Test reverse vertex iterator
        self.assertEqual(list(reversed(self.g)), ["C", "B", "A"])

    def test_edge_iterators(self):
        # Test standard edge iterator
        edges = list(self.g.edges())
        self.assertIn(("A", "B"), edges)
        self.assertIn(("B", "C"), edges)
        
        # Test reverse edge iterator
        rev_edges = list(self.g.edges_reverse())
        self.assertEqual(len(rev_edges), 2)

    def test_adjacent_iterators(self):
        # Test standard adjacent iterator
        adj_b = list(self.g.adjacent_vertices("B"))
        self.assertIn("A", adj_b)
        self.assertIn("C", adj_b)

        # Test forward-only iterator (Variant 11 requirement)
        fwd_b = list(self.g.adjacent_vertices_forward("B"))
        self.assertIn("A", fwd_b)
        self.assertIn("C", fwd_b)

        # Test reverse adjacent iterator
        rev_b = list(self.g.adjacent_vertices_reverse("B"))
        self.assertIn("A", rev_b)

    def test_incident_edge_iterators(self):
        # Test standard incident edge iterator
        inc_b = list(self.g.incident_edges("B"))
        self.assertEqual(len(inc_b), 2)

        # Test reverse incident edge iterator
        rev_inc_b = list(self.g.incident_edges_reverse("B"))
        self.assertEqual(len(rev_inc_b), 2)

    def test_graph_errors(self):
        with self.assertRaises(ValueError):
            self.g.add_edge("A", "Z")

if __name__ == '__main__':
    unittest.main()