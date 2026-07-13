#Функции подсчета средник оценок
def average_student_grade(students, course):
        all_grades = []

        for student in students:
            if course in student.grades:
                all_grades.extend(student.grades[course])

        if not all_grades:
            return 0

        return sum(all_grades) / len(all_grades)


def average_lecturer_grade(lecturers, course):
    all_grades = []

    for lecturer in lecturers:
        if course in lecturer.grades:
            all_grades.extend(lecturer.grades[course])

    if not all_grades:
        return 0

    return sum(all_grades) / len(all_grades)

class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def get_average_grade(self):

        all_grades = []

        for course_grades in self.grades.values():
            all_grades.extend(course_grades)

        if not all_grades:
            return 0

        return sum(all_grades) / len(all_grades)

    def __lt__(self, other):
        if not isinstance(other, Student):
            raise TypeError("Нельзя сравнивать студентов с другим объектом")

        return self.get_average_grade() < other.get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            raise TypeError("Нельзя сравнивать студентов с другим объектом")

        return self.get_average_grade() == other.get_average_grade()

    def __str__(self):
        all_items = 0
        all_summ = 0
        for item in self.grades:
            all_items += len(self.grades[item])
            all_summ += sum(self.grades[item])
        return (f'Имя: {self.name}\nФамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {self.get_average_grade():.2f}\n'
                f'Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n'
                f'Завершенные курсы: {', '.join(self.finished_courses)}'
                )

    def rate_lecture(self, lecturer, course, grade):
        if (
            isinstance(lecturer, Lecturer)
            and course in self.courses_in_progress
            and course in lecturer.courses_attached
            and 1 <= grade <= 10
        ):
            if course in lecturer.grades:
                lecturer.grades[course].append(grade)
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def get_average_grade(self):

        all_grades = []

        for course_grades in self.grades.values():
            all_grades.extend(course_grades)

        if not all_grades:
            return 0

        return sum(all_grades) / len(all_grades)

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            raise TypeError("Нельзя сравнивать лекторов с другим объектом")

        return self.get_average_grade() < other.get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            raise TypeError("Нельзя сравнивать лекторов с другим объектом")

        return self.get_average_grade() == other.get_average_grade()

    def __str__(self):
        all_items=0
        all_summ=0
        for item in self.grades:
            all_items += len(self.grades[item])
            all_summ += sum(self.grades[item])
        return (f'Имя: {self.name}\nФамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {self.get_average_grade():.2f}'
                )




class Reviewer(Mentor):
    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'




#Студенты, лекторы и проверяющие
student_1 = Student('Ольга', 'Петрова', 'Ж')
student_2 = Student('Иван', 'Петров', 'М')

lecturer_1 = Lecturer('Сергей', 'Иванов')
lecturer_2 = Lecturer('Анна', 'Иванова')

reviewer_1 = Reviewer('Никита', 'Смирнов')
reviewer_2 = Reviewer('Екатерина', 'Кузнецова')

#Назначение курсов
student_1.courses_in_progress += ['Python', 'PHP']
student_1.finished_courses += ['Введение в программирование']

student_2.courses_in_progress += ['Python', 'SQL']
student_2.finished_courses += ['Основы алгоритмов']

lecturer_1.courses_attached += ['Python','PHP']
lecturer_2.courses_attached += ['Python', 'Java']

reviewer_1.courses_attached += ['Python','PHP']
reviewer_2.courses_attached += ['Python', 'SQL']

# Оценки студентам за домашние задания
reviewer_1.rate_hw(student_1, 'PHP', 8)
reviewer_1.rate_hw(student_1, 'Python', 9)

reviewer_1.rate_hw(student_2, 'Python', 7)
reviewer_2.rate_hw(student_2, 'SQL', 10)

reviewer_2.rate_hw(student_1, 'Python', 9)
reviewer_2.rate_hw(student_2, 'SQL', 8)

# Оценки лекторам за лекции
student_1.rate_lecture(lecturer_1, 'PHP', 9)
student_2.rate_lecture(lecturer_1, 'Python', 8)

student_1.rate_lecture(lecturer_2, 'Python', 10)
student_2.rate_lecture(lecturer_2, 'SQL', 9)

student_1.rate_lecture(lecturer_2, 'SQL', 8)
student_2.rate_lecture(lecturer_2, 'SQL', 9)

students = [student_1, student_2]
lecturers = [lecturer_1, lecturer_2]


print(student_1)
print(student_2)

print(lecturer_1)
print(lecturer_2)

print(reviewer_1)
print(reviewer_2)

#Средняя оценка студентов и лектора
print(f'Средняя оценка студентов по курсу Python: {round(average_student_grade(students,'Python'), 2)}')
print(f'Средняя оценка лекторов по курсу Python: {round(average_lecturer_grade(lecturers,'Python'), 2)}')