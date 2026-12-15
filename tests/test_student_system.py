import pytest
from repository.student_repository import StudentRepository
from services.student_service import StudentService


def build_service() -> StudentService:
    return StudentService(StudentRepository())


def test_add_and_search_student_normal():
    service = build_service()
    service.add_student("S1", "Ali", 20, "A")
    found = service.search_student("S1")
    assert found is not None
    assert found.name == "Ali"
    assert found.grade == "A"


def test_update_and_delete_student():
    service = build_service()
    service.add_student("S1", "Ali", 20, "A")
    assert service.update_student("S1", "Ali Raza", 21, "B") is True
    assert service.get_student_grade("S1") == "B"
    assert service.delete_student("S1") is True
    assert service.search_student("S1") is None


def test_duplicate_student_id_raises_error():
    service = build_service()
    service.add_student("S1", "Ali", 20, "A")
    with pytest.raises(ValueError):
        service.add_student("S1", "Usman", 21, "B")


def test_invalid_age_and_grade_edge_cases():
    service = build_service()
    with pytest.raises(ValueError):
        service.add_student("S2", "Sara", 0, "A")
    with pytest.raises(ValueError):
        service.add_student("S3", "Bilal", 19, "Z")


def test_get_grade_missing_student_raises_error():
    service = build_service()
    with pytest.raises(LookupError):
        service.get_student_grade("NON_EXISTENT")


def test_count_students_after_add_and_delete():
    service = build_service()
    assert service.count_students() == 0
    service.add_student("S1", "Ali", 20, "A")
    service.add_student("S2", "Sara", 21, "B")
    assert service.count_students() == 2
    service.delete_student("S1")
    assert service.count_students() == 1