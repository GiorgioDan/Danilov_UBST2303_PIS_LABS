students_list = [
    {
        "name": "Кирилл",
        "surname": "Ярмолаев",
        "exams": ["Алгоритмы", "Прикладная информатика", "Базы данных"],
        "marks": [5, 4, 5]
    },
    {
        "name": "Анастасия",
        "surname": "Конюшкина",
        "exams": ["Алгоритмы", "3D моделирование", "WEB-дизайн"],
        "marks": [3, 5, 5]
    },
    {
        "name": "Александр",
        "surname": "Иванов",
        "exams": ["Прикладная информатика", "Архитектура приложений", "WEB-дизайн"],
        "marks": [4, 3, 4]
    },
    {
        "name": "Денис",
        "surname": "Гончаров",
        "exams": ["HTML", "Базы данных", "WEB-разработка"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Галина",
        "surname": "Царькова",
        "exams": ["Алгоритмы", "Базы данных", "WEB-разработка"],
        "marks": [5, 5, 5]
    }
] 

avg_mark = float(input("Введите средний балл: "))

def students_avg_mark(students):
    print(u"Имя".ljust(10), u"Фамилия".ljust(15), u"Экзамены".ljust(60), u"Оценки".ljust(15), u"Средняя оценка".ljust(15))

    for student in students:
        stud_avg_mark = round(sum(student["marks"]) / len(student["marks"]), 2)
        if stud_avg_mark > avg_mark:
            print(student["name"].ljust(10), student["surname"].ljust(15), 
                  str(student["exams"]).ljust(60), str(student["marks"]).ljust(15), str(stud_avg_mark).ljust(15))
        else:
            pass


students_avg_mark(students_list)