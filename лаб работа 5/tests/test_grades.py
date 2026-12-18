from main import add_grade, average, distribution, good_grades

def test_add_grade():
    grades = []
    add_grade(grades, 5)
    assert grades == [5]

def test_average():
    grades = [3, 4, 5]
    assert average(grades) == 4

def test_distribution():
    grades = [2, 3, 3, 4, 5, 5]
    result = distribution(grades)

    assert result == {2: 1, 3: 2, 4: 1, 5: 2}

def test_good_grades():
    grades = [2, 3, 4, 5]
    assert good_grades(grades) == [4, 5]



# py -m pytest -v команда для прповерки пайтста