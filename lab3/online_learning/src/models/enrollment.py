class Enrollment:
    def __init__(self, student, course):
        self.student, self.course, self.progress, self.completed_lessons = student, course, 0.0, []
    def complete_lesson(self, lesson):
        if lesson in self.completed_lessons: raise ValueError("Lesson already completed")
        self.completed_lessons.append(lesson)
        total = sum(len(m.lessons) for m in self.course.modules)
        if total > 0: self.progress = (len(self.completed_lessons) / total) * 100
    def is_completed(self) -> bool: return self.progress >= 100.0