import pytest
from models import Grade, WeightedGrade
from storage import Storage


def test_round_trip(tmp_path, records):
    path = tmp_path / "grades.csv"
    storage = Storage(path)
    storage.save(records)
    loaded = storage.load()
    assert len(loaded) == len(records)
    for old, new in zip(records, loaded):
        assert type(old) == type(new)
        assert old.student == new.student
        assert old.subject == new.subject
        assert old.grade == new.grade
        assert old.weight == new.weight
    if len(records) < 2:
        assert path.read_text(encoding="utf-8").splitlines()[0] == "student,subject,grade"


def test_bad_csv(tmp_path, content):
    path = tmp_path / "grades.csv"
    path.write_text(content, encoding="utf-8")
    with pytest.raises(ValueError):
        Storage(path).load()


def pytest_generate_tests(metafunc):
    if metafunc.function == test_round_trip:
        metafunc.parametrize("records", [
            [], [Grade("Иванов", "Физика", 5)],
            [Grade("Иванов", "Физика", 5), WeightedGrade("Иванов", "Физика", 3, 1.5)]
        ])
    if metafunc.function == test_bad_csv:
        metafunc.parametrize("content", [
            "", "Иванов,Физика,5", "student,subject,grade\nА,Б",
            "student,subject,grade\nА,Б,пять", "student,subject,grade\nА,Б,6",
            "student,subject,grade\n,Б,4", 'student,subject,grade\n"А,Б,5',
            "student,subject,grade,weight\nА,Б,4,0",
        ])
