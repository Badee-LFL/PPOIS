class Module:
    def __init__(self, title: str):
        self.title = title
        self.lessons = []
        
    def add_lesson(self, lesson):
        self.lessons.append(lesson)
        
    def get_duration(self) -> int:
        return sum(getattr(l, 'duration_minutes', 0) for l in self.lessons)