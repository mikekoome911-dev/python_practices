#first class
class Student:

  def __init__(self, student_id, name):
    self.student_id = student_id
    self.name = name
# Private dictionary that maps course codes to scores    
    self._grades = {}  
    
  def add_grade(self, course_code, score):
    if score < 0 or score > 100:
      raise ValueError("Yoh, score must be between 0 and 100.")
    self._grades[course_code] = score

  def get_average(self):
    if not self._grades:
      return 0.0
    return sum(self._grades.values()) / len(self._grades)

  def __repr__(self):
    avg = self.get_average()
    return f"ID: {self.student_id} | {self.name} | GPA Avg: {avg:.1f}%"

#second class
class Course:

  def __init__(self, course_code, title):
    self.course_code = course_code
    self.title = title
    # List of Student objects
    self.enrolled_students = []  

  def enroll_student(self, student):
    if student not in self.enrolled_students:
      self.enrolled_students.append(student)
    else:
      print(f"{student.name} is already enrolled in {self.course_code}.")

  def get_class_average(self):
    scores = []
    for student in self.enrolled_students:
      if self.course_code in student._grades:
        scores.append(student._grades[self.course_code])

    if not scores:
      return 0.0
    return sum(scores) / len(scores)

#third class
class StudentManager:

  def __init__(self):
#student_id is keyed student_object    
    self.students = {}  
#course_code is keyed to course_object    
    self.courses = {}  

  def add_new_student(self, student_id, name):
    if student_id in self.students:
      print("Student ID already exists.")
    else:
      self.students[student_id] = Student(student_id, name)
      print(f"Added student: {name}")

  def create_new_course(self, course_code, title):
    if course_code in self.courses:
      print("Course code already exists.")
    else:
      self.courses[course_code] = Course(course_code, title)
      print(f"Created course: {title}")

  def enroll_student(self, student_id, course_code):
    if student_id not in self.students:
      print("Student not found.")
      return
    if course_code not in self.courses:
      print("Course not found.")
      return

    student = self.students[student_id]
    course = self.courses[course_code]
    course.enroll_student(student)
    print(f"Enrolled {student.name} in {course.title}.")

  def record_grade(self, student_id, course_code, score):
    if student_id not in self.students:
      print("Student not found.")
      return
    if course_code not in self.courses:
      print("Course not found.")
      return

    student = self.students[student_id]
    course = self.courses[course_code]

    if student not in course.enrolled_students:
      print(f"{student.name} is not enrolled in {course_code}.")
      return

    try:
      student.add_grade(course_code, score)
      print(f"Recorded {score}% for {student.name} in {course_code}.")
    except ValueError as e:
      print(f"Error: {e}")

  def get_top_student(self):
    if not self.students:
      return None
# Finds the student object with the highest get_average()
    return max(self.students.values(), key=lambda s: s.get_average())


#Interactive CLI Interface 
def run_cli():
  manager = StudentManager()

  while True:
    print(" \n    University Of BNP Registrar System   ")
    print("1. Add New Student")
    print("2. Create New Course")
    print("3. Enroll Student in Course")
    print("4. Record Student Grade")
    print("5. View All Students")
    print("6. View Course Average")
    print("7. View Top-Performing Student")
    print("8. Exit")

    choice = input("Select an option (1-8): ").strip()

    if choice == "1":
      s_id = input("Enter Student ID (e.g., S101): ").strip()
      name = input("Enter Student Name: ").strip()
      manager.add_new_student(s_id, name)

    elif choice == "2":
      c_code = input("Enter Course Code (e.g., CS101): ").strip()
      title = input("Enter Course Title: ").strip()
      manager.create_new_course(c_code, title)

    elif choice == "3":
      s_id = input("Enter Student ID: ").strip()
      c_code = input("Enter Course Code: ").strip()
      manager.enroll_student(s_id, c_code)

    elif choice == "4":
      s_id = input("Enter Student ID: ").strip()
      c_code = input("Enter Course Code: ").strip()
      try:
        score = float(input("Enter Score (0-100): "))
        manager.record_grade(s_id, c_code, score)
      except ValueError:
        print("Invalid input. Please enter a number for the score.")

    elif choice == "5":
      print("\n--- Registered Students ---")
      if not manager.students:
        print("No students registered.")
      for student in manager.students.values():
        print(student)  

    elif choice == "6":
      c_code = input("Enter Course Code: ").strip()
      if c_code in manager.courses:
        course = manager.courses[c_code]
        print(f"{course.title} Class Average: {course.get_class_average():.1f}%")
      else:
        print("Course not found.")

    elif choice == "7":
      top_student = manager.get_top_student()
      if top_student:
        print("\nTop Student:", top_student)
      else:
        print("No students in the system yet.")

    elif choice == "8":
      print("Exiting system.... Goodbye please dont return if you have not applied anything!!!")
      break

    else:
      print("Invalid option. Please choose 1-8, OR ELSE!!!.")


# Start the program
if __name__ == "__main__":
  run_cli()
