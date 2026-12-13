import sqlite3

connection = sqlite3.connect("universty.db")
cursor = connection.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS students (
id INTEGER PRIMARY AUTOINCREMENT,
name TEXT NOT NULL, 
age INTEGER, 
major TEXT,
)""")
cursor.execute("""CREATE TABLE IF NOT EXISTS courses(
course_id INTEGER PRIMARY KEY AUTOINCREMENT,
course_name TEXT NOT NULL,
instructor TEXT
)""")
cursor.execute("""CREATE TABLE IF NOT EXISTS student_courses(
student_id INTEGER,
course_id INTEGER,
FOREIGN KEY(student_id) REFERENCES students(id),
FOREIGN KEY(course_id) REFERENCES courses(course_id)
)""")
connection.commit()


def add_student():
    name = input("Як тебе звати")
    age = int(input("скоко тебе лет"))
    major = input("Где учишься чушпан")
    cursor.execute('INSERT INTO students (name,age,major) VALUES (?,?,?)', (name, age, major))
    connection.commit()
    print("Студент чушпан додано")


def add_course():
    course_name = input("Назва курсу")
    instructor = input("Кто викладач с тяп ляпа")
    cursor.execute('INSERT INTO curses (course_name, instructor) VALUES (?,?)', (course_name, instructor))
    connection.commit()
    print("Додано курс")

def show_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    print("\n список студентов:")
    for student in students:
        print(student)

def show_curses():
    cursor.execute("SELECT * FROM courses")
    courses = cursor.fetchall()
    print("\n список курсов:")
    for course in courses:
        print(course)

def update_student():
    student_id = int(input("Введить айди"))
    new_name = input("Введить новое имя")
    new_age = int(input("Введить свой возраст скорлупа"))
    new_major = input("Новоя специальсность")
    cursor.execute("""UPDATE students SET name=?, age=?, major=? WHERE id = ?""",(new_name, new_age, new_major, student_id))
    connection.commit()
    print("Дані оновлені")


def enroll_student_in_course():
    student_id = int(input("Введіть ID студента: "))
    course_id = int(input("Введіть ID курсу: "))
    cursor.execute("INSERT INTO student_courses (student_id, course_id) VALUES (?, ?)", (student_id, course_id))
    connection.commit()
    print("Студент успішно зареєстрований на курс.")


def show_students_in_course():
    course_id = int(input("Введіть ID курсу: "))
    cursor.execute("""SELECT students.id, students.name, students.age, students.major
                      FROM students
                      JOIN student_courses ON students.id = student_courses.student_id
                      WHERE student_courses.course_id = ?""", (course_id,))
    students_in_course = cursor.fetchall()
    print(f"\nСтуденти на курсі {course_id}:")
    for student in students_in_course:
        print(student)
while True:
    while True:
        print("\n1. додати нового студента")
        print("2. додати новий курс")
        print("3. показати список студентів")
        print("4. показати список курсів")
        print("5. редагувати інформацію про студента")
        print("6. зареєструвати студента на курс")
        print("7. показати студентів на конкретному курсі")
        print("0. вийти з програми")
        choice = input("Виберіть опцію(1-8): ")

        if choice == '1':
            add_student()
        elif choice == '2':
            add_course()
        elif choice == '3':
            show_courses()
        elif choice == '4':
            show_students()
        elif choice == '5':
            update_student()
        elif choice == '6':
            enroll_student_in_course()
        elif choice == '7':
            show_students_in_course()
        elif choice == '0':
            print("Програма завершена.")
            break
        else:
            print("Невірний вибір. Спробуйте ще раз.")

