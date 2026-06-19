# Визначення класу Teacher
class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects = set()


def create_schedule(subjects, teachers):
    # Предмети, які ще потрібно покрити
    uncovered_subjects = set(subjects)

    # Очищаємо попередні призначення
    for teacher in teachers:
        teacher.assigned_subjects = set()

    available_teachers = teachers.copy()
    selected_teachers = []

    while uncovered_subjects:
        best_teacher = None
        best_covered_subjects = set()

        # Знаходимо викладача, який покриває найбільше
        # ще не призначених предметів
        for teacher in available_teachers:
            covered_subjects = (
                teacher.can_teach_subjects & uncovered_subjects
            )

            if not covered_subjects:
                continue

            if (
                best_teacher is None
                or len(covered_subjects) > len(best_covered_subjects)
                or (
                    len(covered_subjects) == len(best_covered_subjects)
                    and teacher.age < best_teacher.age
                )
            ):
                best_teacher = teacher
                best_covered_subjects = covered_subjects

        # Неможливо покрити всі предмети
        if best_teacher is None:
            return None

        # Призначаємо предмети викладачу
        best_teacher.assigned_subjects = set(best_covered_subjects)

        selected_teachers.append(best_teacher)

        # Видаляємо покриті предмети
        uncovered_subjects -= best_covered_subjects

        # Викладач більше не бере участі у виборі
        available_teachers.remove(best_teacher)

    return selected_teachers


if __name__ == '__main__':
    # Множина предметів
    subjects = {
        'Математика',
        'Фізика',
        'Хімія',
        'Інформатика',
        'Біологія'
    }

    # Список викладачів
    teachers = [
        Teacher(
            'Олександр',
            'Іваненко',
            45,
            'o.ivanenko@example.com',
            {'Математика', 'Фізика'}
        ),
        Teacher(
            'Марія',
            'Петренко',
            38,
            'm.petrenko@example.com',
            {'Хімія'}
        ),
        Teacher(
            'Сергій',
            'Коваленко',
            50,
            's.kovalenko@example.com',
            {'Інформатика', 'Математика'}
        ),
        Teacher(
            'Наталія',
            'Шевченко',
            29,
            'n.shevchenko@example.com',
            {'Біологія', 'Хімія'}
        ),
        Teacher(
            'Дмитро',
            'Бондаренко',
            35,
            'd.bondarenko@example.com',
            {'Фізика', 'Інформатика'}
        ),
        Teacher(
            'Олена',
            'Гриценко',
            42,
            'o.grytsenko@example.com',
            {'Біологія'}
        )
    ]

    # Створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення результату
    if schedule:
        print("Розклад занять:\n")

        for teacher in schedule:
            print(
                f"{teacher.first_name} {teacher.last_name}, "
                f"{teacher.age} років, email: {teacher.email}"
            )
            print(
                f"   Викладає предмети: "
                f"{', '.join(sorted(teacher.assigned_subjects))}\n"
            )
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")