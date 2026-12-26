from math import isfinite

from grades_data import MIN_GRADE, MAX_GRADE


class Grade:
    def __init__(self, student, subject, grade):
        if not student.strip() or not subject.strip():
            raise ValueError("Укажите студента и предмет")
        if type(grade) is not int or not MIN_GRADE <= grade <= MAX_GRADE:
            raise ValueError("Введите целую оценку от 2 до 5")
        self._student = student.strip()
        self._subject = subject.strip()
        self._grade = grade
        self._weight = 1

    def get_student(self):
        return self._student

    def get_subject(self):
        return self._subject

    def get_grade(self):
        return self._grade

    def get_weight(self):
        return self._weight

    student = property(get_student)
    subject = property(get_subject)
    grade = property(get_grade)
    weight = property(get_weight)

    def value(self):
        return self.grade

    def __str__(self):
        return f"{self.student} — {self.subject} — {self.grade}"


class WeightedGrade(Grade):
    def __init__(self, student, subject, grade, weight=1):
        super().__init__(student, subject, grade)
        if not isfinite(weight) or weight <= 0:
            raise ValueError("Вес должен быть положительным числом")
        self._weight = weight

    def value(self):
        return self.grade * self.weight

    def __str__(self):
        return f"{super().__str__()} (вес {self.weight:g})"


class GradeBook:
    def __init__(self, grades=()):
        self.load(grades)

    def load(self, grades):
        records = list(grades)
        if not all(isinstance(g, Grade) for g in records):
            raise TypeError("Ожидались объекты Grade")
        self._grades = records

    def get_grades(self):
        return tuple(self._grades)

    grades = property(get_grades)

    def add_grade(self, grade):
        if not isinstance(grade, Grade):
            raise TypeError("Ожидался объект Grade")
        self._grades.append(grade)

    def _average(self, records):
        total = 0
        weight = 0
        for g in records:
            total += g.value()
            weight += g.weight
        if weight == 0:
            return 0
        return total / weight

    def average(self):
        return self._average(self._grades)

    def _group(self, by_student):
        groups = {}
        for g in self._grades:
            key = g.student if by_student else g.subject
            if key not in groups:
                groups[key] = []
            groups[key].append(g)
        return groups

    def average_by_student(self):
        return {s: self._average(items) for s, items in self._group(True).items()}

    def average_by_subject(self):
        return {s: self._average(items) for s, items in self._group(False).items()}

    def top_students(self, n=3):
        if n < 1:
            raise ValueError("Количество должно быть положительным")
        averages = self.average_by_student()
        names = sorted(averages)
        names.sort(key=averages.get, reverse=True)
        return [(name, averages[name]) for name in names[:n]]

    def excellent_students(self):
        groups = self._group(True)
        for name in sorted(groups):
            if all(g.grade == 5 for g in groups[name]):
                yield name

    def losers(self):
        groups = self._group(True)
        for name in sorted(groups):
            if any(g.grade == 2 for g in groups[name]):
                yield name

    def subjects(self):
        for subject in sorted(self._group(False)):
            yield subject

    def distribution(self):
        counts = dict.fromkeys(range(MIN_GRADE, MAX_GRADE + 1), 0)
        for g in self._grades:
            counts[g.grade] += 1
        return counts

    def good_grades(self):
        return [g.grade for g in self._grades if g.grade >= 4]

    def double(self):
        return [g.grade * 2 for g in self._grades]

    def unique(self):
        return sorted({g.grade for g in self._grades})
