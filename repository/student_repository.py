## @file student_repository.py
#  @brief Provides in-memory storage and lookup operations for Student records.

from models.student import Student


class StudentRepository:
    """@brief Stores and retrieves Student objects by student ID."""

    def __init__(self) -> None:
        """@brief Initializes an empty in-memory student dictionary."""
        self._students: dict[str, Student] = {}

    def find_by_id(self, student_id: str) -> Student | None:
        """@brief Finds a student record by ID.

        @param student_id Unique identifier to search for.
        @return Matching Student instance if found, otherwise None.
        """
        return self._students.get(student_id)

    def save(self, student: Student) -> None:
        """@brief Inserts or updates a Student record in storage.

        @param student Validated Student instance to save.
        @return None
        """
        self._students[student.student_id] = student

    def delete(self, student_id: str) -> bool:
        """@brief Deletes a student record by ID.

        @param student_id Unique identifier of the student to remove.
        @return True if a record was deleted, False if not found.
        """
        return self._students.pop(student_id, None) is not None

    def get_all(self) -> list[Student]:
        """@brief Returns all stored student records.

        @return List of all Student instances currently in memory.
        """
        return list(self._students.values())