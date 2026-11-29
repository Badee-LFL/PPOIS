from .user import User
from src.exceptions import AlreadyEnrolledException, CertificateNotEligibleException
class Student(User):
    def __init__(self, user_id: int, name: str, email: str, student_number: str):
        super().__init__(user_id, name, email)
        self.student_number, self.enrollments, self.completed_courses = student_number, [], []
    def enroll(self, course, enrollment_obj):
        if course in self.completed_courses: raise AlreadyEnrolledException("Already completed.")
        self.enrollments.append(enrollment_obj)
    def receive_certificate(self, course):
        if course not in [e.course for e in self.enrollments]: raise CertificateNotEligibleException("Not enrolled.")
        self.completed_courses.append(course)