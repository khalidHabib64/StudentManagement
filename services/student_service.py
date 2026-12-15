#  @file student_service.py
#  @brief Implements business logic and service-level operations for students.

from models.student import Student
from repository.student_repository import StudentRepository


class StudentService:
    """@brief Coordinates student CRUD rules and hides repository internals."""

    def __init__(self, repository: StudentRepository) -> None:
        """@brief Initializes the service with a repository dependency.

        @param repository StudentRepository instance used for data access.
        """
        self._repo = repository

    def add_student(self, student_id: str, name: str, age: int, grade: str) -> None:
        """@brief Adds a new student after checking for duplicate IDs.

        @param student_id Unique student ID.
        @param name Student full name.
        @param age Student age in years.
        @param grade Student grade (A-F).
        @return None
        @throws ValueError If student_id already exists or validation fails.
        """
        if self._repo.find_by_id(student_id):
            raise ValueError(f"Student with ID '{student_id}' already exists.")
        student = Student(student_id, name, age, grade)
        self._repo.save(student)

    def get_all_students(self) -> list[Student]:
        """@brief Retrieves all students from the repository.

        @return List of Student records.
        """
        return self._repo.get_all()

    def search_student(self, student_id: str) -> Student | None:
        """@brief Searches for a student by ID.

        @param student_id Target student ID.
        @return Student object if found, else None.
        """
        return self._repo.find_by_id(student_id)

    def update_student(self, student_id: str, name: str, age: int, grade: str) -> bool:
        """@brief Updates an existing student's details by ID.

        @param student_id Target student ID.
        @param name New name.
        @param age New age.
        @param grade New grade.
        @return True if updated successfully, False if student ID was not found.
        @throws ValueError If updated fields fail validation.
        """
        student = self._repo.find_by_id(student_id)
        if not student:
            return False
        student.update_details(name, age, grade)
        return True

    def delete_student(self, student_id: str) -> bool:
        """@brief Deletes a student record by ID.

        @param student_id Target student ID.
        @return True if deleted, False if not found.
        """
        return self._repo.delete(student_id)

    def get_student_grade(self, student_id: str) -> str:
        """@brief Fetches a student's grade through a service facade method.

        @param student_id Target student ID.
        @return Student's letter grade.
        @throws LookupError If no student exists with the given ID.
        """
        student = self._repo.find_by_id(student_id)
        if not student:
            raise LookupError(f"Student '{student_id}' not found.")
        return student.grade

    def count_students(self) -> int:
        """@brief Returns the total number of registered students.

        @return Total count of Student records in the repository.
        """
        return len(self._repo.get_all())