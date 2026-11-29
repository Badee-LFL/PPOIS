from src.models import *

def main_menu():
    print("=== Online Learning Platform CLI ===")
    
    # 1. Setup Instructors
    inst1 = Instructor("Dr. Smith")
    inst2 = Instructor("Prof. Johnson")
    
    # 2. Setup 3 Different Courses
    course1 = Course("MATH101", "Calculus I", inst1, 99.99)
    course2 = Course("CS101", "Intro to Programming", inst2, 49.99)
    course3 = Course("ART101", "History of Art", inst1, 29.99)
    
    # 3. Add Lessons to Course 1 (Calculus)
    mod1 = Module("Module 1: Limits")
    mod1.add_lesson(Lesson("Intro to Limits"))
    mod1.add_lesson(Lesson("Calculating Limits"))
    course1.add_module(mod1)
    
    # 4. Add Lessons to Course 2 (Programming)
    mod2 = Module("Module 1: Python Basics")
    mod2.add_lesson(Lesson("Variables"))
    mod2.add_lesson(Lesson("Loops"))
    mod2.add_lesson(Lesson("Functions"))
    course2.add_module(mod2)
    
    # 5. Add Lessons to Course 3 (Art)
    mod3 = Module("Module 1: Renaissance")
    mod3.add_lesson(Lesson("Da Vinci"))
    course3.add_module(mod3)

    # Put them in a catalog list
    catalog = [course1, course2, course3]
    
    # Create a student
    student = Student(2, "Jane", "jane@email.com", "S12345")

    while True:
        print("\n--- MAIN MENU ---")
        print("1. View Available Courses")
        print("2. Enroll in a Course")
        print("3. Complete a Lesson")
        print("4. View My Progress")
        print("5. Exit")
        choice = input("Select an option: ").strip()

        if choice == "1":
            print("\n--- COURSE CATALOG ---")
            for i, course in enumerate(catalog, 1):
                print(f"{i}. {course.title} | Price: ${course.price} | Duration: {course.calculate_total_duration()} mins")
                
        elif choice == "2":
            print("\n--- ENROLLMENT ---")
            course_name = input("Enter the exact name of the course you want to enroll in: ").strip()
            
            # Find the course in the catalog
            target_course = next((c for c in catalog if c.title.lower() == course_name.lower()), None)
            
            if not target_course:
                print("Course not found! Please check the spelling.")
                continue
                
            try:
                enrollment = Enrollment(student, target_course)
                student.enroll(target_course, enrollment)
                print(f"Successfully enrolled in {target_course.title}!")
            except AlreadyEnrolledException as e:
                print(f"Enrollment failed: {e}")

        elif choice == "3":
            print("\n--- COMPLETE LESSON ---")
            if not student.enrollments:
                print("You are not enrolled in any courses yet!")
                continue
                
            # Show current enrollments
            print("Your active enrollments:")
            for i, enr in enumerate(student.enrollments, 1):
                print(f"{i}. {enr.course.title} (Current Progress: {enr.progress:.1f}%)")
                
            try:
                enr_idx = int(input("Select enrollment number: ")) - 1
                active_enr = student.enrollments[enr_idx]
            except (ValueError, IndexError):
                print("Invalid selection.")
                continue
                
            # Show lessons in that course
            print(f"\nLessons available in {active_enr.course.title}:")
            all_lessons = []
            for mod in active_enr.course.modules:
                for lesson in mod.lessons:
                    status = "Completed" if lesson.title in active_enr.completed_lessons else "Pending"
                    print(f"- {lesson.title} [{status}]")
                    all_lessons.append(lesson)
            
            lesson_name = input("\nEnter the exact name of the lesson you just completed: ").strip()
            
            target_lesson = next((l for l in all_lessons if l.title.lower() == lesson_name.lower()), None)
            
            if not target_lesson:
                print("Lesson not found!")
                continue
                
            try:
                active_enr.complete_lesson(target_lesson)
                print(f"Successfully completed '{target_lesson.title}'!")
                print(f"New Progress Calculation: ({len(active_enr.completed_lessons)} completed / {len(all_lessons)} total) * 100 = {active_enr.progress:.1f}%")
            except ValueError as e:
                print(f"Cannot complete lesson: {e}")

        elif choice == "4":
            print("\n--- MY PROGRESS ---")
            if not student.enrollments:
                print("You are not enrolled in any courses.")
            for enr in student.enrollments:
                print(f"Course: {enr.course.title} | Progress: {enr.progress:.1f}% | Status: {'Completed' if enr.is_completed() else 'In Progress'}")

        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main_menu()