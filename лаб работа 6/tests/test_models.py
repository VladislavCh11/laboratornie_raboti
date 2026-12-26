import inspect
import pytest
from models import Grade, GradeBook, WeightedGrade


a = Grade("Иванов", "Физика", 5)
b = Grade("Петров", "Физика", 2)
c = WeightedGrade("Петров", "История", 5, 2)


def test_str():
    assert str(a) == "Иванов — Физика — 5"
    assert str(c) == "Петров — История — 5 (вес 2)"


def test_value(record, expected):
    assert isinstance(record, Grade)
    assert record.value() == expected


def test_reports(records, students, subjects, top):
    book = GradeBook()
    book.load(records)
    assert book.average_by_student() == students
    assert book.average_by_subject() == subjects
    assert book.top_students() == top
    assert book.top_students(1) == top[:1]


def test_read_only():
    source = [a]
    book = GradeBook(source)
    source.clear()
    assert book.grades == (a,)
    with pytest.raises(AttributeError):
        book.grades = ()
    with pytest.raises(AttributeError):
        book.grades.append(b)
    with pytest.raises(AttributeError):
        book.grades[0].grade = 3


def test_generators():
    book = GradeBook([a, b, c])
    for result, expected in [(book.excellent_students(), ["Иванов"]),
                             (book.losers(), ["Петров"]),
                             (book.subjects(), ["История", "Физика"])]:
        assert inspect.isgenerator(result)
        assert list(result) == expected


def test_old_commands():
    book = GradeBook()
    assert book.average() == 0
    for mark in [2, 3, 3, 4, 5, 5]:
        book.add_grade(Grade("Иванов", "Физика", mark))
    assert book.distribution() == {2: 1, 3: 2, 4: 1, 5: 2}
    assert book.good_grades() == [4, 5, 5]
    assert book.average() == pytest.approx(22 / 6)
    assert book.unique() == [2, 3, 4, 5]
    assert book.double() == [4, 6, 6, 8, 10, 10]


def pytest_generate_tests(metafunc):
    if metafunc.function == test_value:
        metafunc.parametrize("record, expected", [(a, 5), (c, 10)])
    if metafunc.function == test_reports:
        metafunc.parametrize("records, students, subjects, top", [
            ([], {}, {}, []),
            ([a], {"Иванов": 5}, {"Физика": 5}, [("Иванов", 5)]),
            ([a, b, c], {"Иванов": 5, "Петров": 4}, {"Физика": 3.5, "История": 5},
             [("Иванов", 5), ("Петров", 4)]),
            ([c, a], {"Петров": 5, "Иванов": 5}, {"История": 5, "Физика": 5},
             [("Иванов", 5), ("Петров", 5)]),
        ])
