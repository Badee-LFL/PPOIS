import unittest
from src.models import User, Student, Course, Enrollment, Payment
from src.exceptions import *

class TestLab3OnlineLearning(unittest.TestCase):
    def setUp(self):
        self.student = Student(1, "Jane", "jane@test.com", "S1")
        self.course = Course("C1", "Test Course", "Instructor", 100.0)
        self.enrollment = Enrollment(self.student, self.course)

    def test_enrollment(self):
        self.student.enroll(self.course, self.enrollment)
        self.assertEqual(len(self.student.enrollments), 1)
        with self.assertRaises(AlreadyEnrolledException):
            self.student.completed_courses.append(self.course)
            self.student.enroll(self.course, self.enrollment)

    def test_payment(self):
        p = Payment(100, "Card")
        p.process()
        self.assertEqual(p.status, "Completed")
        with self.assertRaises(PaymentFailedException):
            Payment(-10, "Card").process()

    def test_certificate(self):
        self.student.enroll(self.course, self.enrollment)
        self.student.receive_certificate(self.course)
        self.assertIn(self.course, self.student.completed_courses)

    def test_enrollment_progress_and_completion(self):
        # This covers the missing lines 5-8 in enrollment.py
        self.enrollment.complete_lesson("Lesson 1")
        self.assertEqual(self.enrollment.progress, 0.0) # Progress is 0 because course has no modules yet
        
        # Add a module with a lesson so we can test 100% completion
        class MockLesson: pass
        class MockModule:
            lessons = [MockLesson()]
            
        self.course.add_module(MockModule())
        self.enrollment.complete_lesson("Lesson 2")
        self.assertTrue(self.enrollment.is_completed())

        # Test the ValueError for completing the same lesson twice
        with self.assertRaises(ValueError):
            self.enrollment.complete_lesson("Lesson 2")

if __name__ == '__main__':
    unittest.main()