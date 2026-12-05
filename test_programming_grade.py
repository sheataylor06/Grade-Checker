import pytest


from programming_grade import classify_grade


def test_a_grade_requirements_met():
    assert classify_grade("A", 3, 12, 8, 8) is True


def test_a_grade_requirements_not_met():
    assert classify_grade("A", 2, 10, 7, 6) == {
        "check_ins": 1,
        "EAs": 2,
        "PAs": 1,
        "Quizzes": 2,
    }


def main():
    # Run the tests
    pytest.main()


if __name__ == "__main__":
    main()

