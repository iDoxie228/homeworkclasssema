class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
    
    def __str__(self):
        avg = self.average_grade()
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {avg}\n'
                f'Курсы в процессе изучения: {", ".join(self.courses_in_progress)}\n'
                f'Завершенные курсы: {", ".join(self.finished_courses)}')
    
    def __lt__(self, other):  # < (меньше)
        return self.average_grade() < other.average_grade()
    
    def __le__(self, other):  # <= (меньше или равно)
        return self.average_grade() <= other.average_grade()
    
    def __eq__(self, other):  # == (равно)
        return self.average_grade() == other.average_grade()

    def average_grade(self):
        all_grades = [grade for grade_list in self.grades.values() for grade in grade_list]
        if all_grades:
            return sum(all_grades) / len(all_grades)
        else:
            return 0

    def rate_lecturer(self, lecturer, course, grade):
        if (isinstance(lecturer, Lecturer) and
            course in self.courses_in_progress and
            course in lecturer.courses_attached):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else: 
            return "Ошибка"
    
    def average_grade_for_course(self, course):
        #Средняя оценка студента по конкретному курсу
        if course in self.grades and self.grades[course]:
            return sum(self.grades[course]) / len(self.grades[course])
        return 0

        
class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
    
    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'
        
    
class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
    
    def average_grade(self):
        all_grades = [grade for grade_list in self.grades.values() for grade in grade_list]
        if all_grades:
            return sum(all_grades) / len(all_grades)
        else:
            return 0
    
    def __str__(self):
        avg = self.average_grade()
        return f'Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {avg}'
    
    def __lt__(self, other):  # < (меньше)
        return self.average_grade() < other.average_grade()
    
    def __le__(self, other):  # <= (меньше или равно)
        return self.average_grade() <= other.average_grade()
    
    def __eq__(self, other):  # == (равно)
        return self.average_grade() == other.average_grade()
    
    def average_grade_for_course(self, course):
        #Средняя оценка лектора по конкретному курсу
        if course in self.grades and self.grades[course]:
            return sum(self.grades[course]) / len(self.grades[course])
        return 0


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка' 
        
def average_homework_grade_for_course(students, course):
    #Средняя оценка за ДЗ всех студентов по курсу
    all_grades = []
    for student in students:
        if course in student.grades:
            all_grades.extend(student.grades[course])
    return sum(all_grades) / len(all_grades) if all_grades else 0


def average_lecture_grade_for_course(lecturers, course):
    #Средняя оценка за лекции всех лекторов по курсу
    all_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            all_grades.extend(lecturer.grades[course])
    return sum(all_grades) / len(all_grades) if all_grades else 0


lecturer = Lecturer('Иван', 'Иванов')
lecturer_2 = Lecturer('Семик', 'Семикович')
reviewer = Reviewer('Пётр', 'Петров')
reviewer_2 = Reviewer('Анна', 'Смирнова')
student = Student('Алёхина', 'Ольга', 'Ж')
student_2 = Student('Аникина', 'Мария', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']
student_2.courses_in_progress += ['Python', 'Java']
lecturer_2.courses_attached += ['Python', 'Java']
reviewer.courses_attached += ['Python', 'C++']

student.finished_courses += ['GIT', 'C#']
student_2.finished_courses += ['excel', 'word']

student.rate_lecturer(lecturer, 'Python', 9)
student.rate_lecturer(lecturer, 'Python', 8)
student_2.rate_lecturer(lecturer_2, 'Python', 9)
student_2.rate_lecturer(lecturer_2, 'Python', 2)
reviewer.rate_hw(student_2, 'Python', 10)
reviewer.rate_hw(student_2, 'Python', 9)
reviewer.rate_hw(student, 'Python', 10)
reviewer.rate_hw(student, 'Python', 6)

student.rate_lecturer(lecturer, 'Python', 7)
print(f"Средняя студента: {student.average_grade()}")
print(f"Средняя лектора: {lecturer.average_grade()}")
print(f"Средняя студента 2: {student_2.average_grade()}")
print(f"Средняя лектора 2: {lecturer_2.average_grade()}")
    
print("\nПроверяющий:")
print(reviewer)
print("\nПроверяющий 2:")
print(reviewer_2)
    
print("\nЛектор:")
print(lecturer)
print(lecturer_2)
    
print("\nСтудент:")
print(student)
print(student_2)

print(student>lecturer)
print(lecturer==student)
print(student<lecturer)

all_students = [student, student_2]
all_lecturers = [lecturer, lecturer_2]

avg_python_hw = average_homework_grade_for_course(all_students, 'Python')
avg_python_lecture = average_lecture_grade_for_course(all_lecturers, 'Python')

print(f"\nСредние по курсу Python:")
print(f"  Все студенты (ДЗ): {avg_python_hw:.1f}")
print(f"  Все лекторы (лекции): {avg_python_lecture:.1f}")

# Средние по курсам для каждого
print(f"\nСредние по курсам:")
print(f"{student.name}: Python={student.average_grade_for_course('Python'):.1f}")
print(f"{student_2.name}: Python={student_2.average_grade_for_course('Python'):.1f}")
print(f"{lecturer.name}: Python={lecturer.average_grade_for_course('Python'):.1f}")
print(f"{lecturer_2.name}: Python={lecturer_2.average_grade_for_course('Python'):.1f}")