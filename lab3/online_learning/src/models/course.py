class Course:
    def __init__(self, course_id: str, title: str, instructor, price: float):
        if price < 0: raise ValueError("Price cannot be negative")
        self.course_id, self.title, self.instructor, self.price = course_id, title, instructor, price
        self.modules, self.reviews, self.is_published = [], [], False
    def add_module(self, module): self.modules.append(module)
    def publish(self): self.is_published = True
    def calculate_total_duration(self) -> int: return sum(m.get_duration() for m in self.modules)