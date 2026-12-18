# Отличники: все оценки студента равны 5
def excellent_students(records):
    students = {s for s, _, _ in records}
    return (s for s in sorted(students)
            if all(g == 5 for st, _, g in records if st == s))

# Должники: есть хотя бы одна двойка
def debtors(records):
    students = {s for s, _, _ in records}
    return (s for s in sorted(students)
            if any(g == 2 for st, _, g in records if st == s))

# Предметы: генератор по списку
def subjects(records):
    return (sub for sub in sorted({sub for _, sub, _ in records}))

# Средний балл через генератор
def average_grade(records):
    if len(records) == 0:
        return 0
    return sum(g for _, _, g in records) / len(records)