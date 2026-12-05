from src.sorting import in_place_merge_sort, bogosort
from src.graph import WirthGraph

class CustomStudent:
    def __init__(self, name: str, grade: int):
        self.name, self.grade = name, grade
    def __repr__(self): return f"{self.name}({self.grade})"

def main_menu():
    print("=== Lab 4: Generic Programming CLI ===")
    while True:
        print("\n--- MAIN MENU ---")
        print("1. Test In-place Merge Sort (Ints)")
        print("2. Test Bogosort (Ints)")
        print("3. Test Custom Object Sort")
        print("4. Test Wirth Graph (Variant 11)")
        print("5. Exit")
        choice = input("Select an option: ").strip()

        if choice == "1":
            arr = [5, 2, 9, 1, 5, 6]
            print(f"Before: {arr}")
            in_place_merge_sort(arr)
            print(f"After:  {arr}")
        elif choice == "2":
            arr = [3, 1, 2]
            print(f"Before: {arr}")
            bogosort(arr)
            print(f"After:  {arr}")
        elif choice == "3":
            students = [CustomStudent("Alice", 85), CustomStudent("Bob", 92), CustomStudent("Charlie", 78)]
            print(f"Before: {students}")
            in_place_merge_sort(students, compare=lambda a, b: a.grade < b.grade)
            print(f"After:  {students}")
        elif choice == "4":
            g = WirthGraph[str]()
            g.add_vertex("A"); g.add_vertex("B"); g.add_vertex("C")
            g.add_edge("A", "B"); g.add_edge("B", "C"); g.add_edge("C", "A")
            print(f"Vertices: {list(g)}")
            print(f"Edges: {list(g.edges())}")
            print(f"Adjacent to B: {list(g.adjacent_vertices('B'))}")
            print(f"Forward-only adjacent to B: {list(g.adjacent_vertices_forward('B'))}")
            print(f"Reverse Edges: {list(g.edges_reverse())}")
        elif choice == "5":
            break

if __name__ == "__main__":
    main_menu()