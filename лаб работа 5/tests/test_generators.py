import inspect
import pytest
from generators import average_grade, debtors, excellent_students, subjects


def test_generators_functions():
    cases = [
        (
            [
                ("Иванов", "Математика", 5),
                ("Иванов", "Физика", 5),
                ("Петров", "Математика", 2),
                ("Сидоров", "История", 4),
            ],
            ["Иванов"],
            ["Петров"],
            ["История", "Математика", "Физика"],
            4.0,
        ),
        (
            [],
            [],
            [],
            [],
            0,
        ),
    ]

    for records, exp_excellent, exp_debtors, exp_subjects, exp_avg in cases:
        exc_gen = excellent_students(records)
        deb_gen = debtors(records)
        sub_gen = subjects(records)

        assert inspect.isgenerator(exc_gen)
        assert inspect.isgenerator(deb_gen)
        assert inspect.isgenerator(sub_gen)

        assert list(exc_gen) == exp_excellent
        assert list(deb_gen) == exp_debtors
        assert list(sub_gen) == exp_subjects
        assert average_grade(records) == pytest.approx(exp_avg)
