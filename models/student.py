## @file student.py
#  @brief Defines the Student entity, field validation, and formatting helpers.

from dataclasses import dataclass

VALID_GRADES = {'A', 'B', 'C', 'D', 'F'}


@dataclass
class Student:
    """@brief Represents a student record in the management system.

    @param student_id Unique identifier for the student.
    @param name Full name of the student.
    @param age Student age in years (must be greater than 0).
    @param grade Academic grade (A, B, C, D, or F).
    """

    student_id: str
    name: str
    age: int
    grade: str

    def __post_init__(self) -> None:
        """@brief Normalizes grade casing and runs initial validation."""
        self.grade = self.grade.strip().upper()
        self.validate()

    def validate(self) -> None:
        """@brief Validates all Student attributes against domain rules.

        @return None
        @throws ValueError If student_id or name is empty, age <= 0, or grade is invalid.
        """
        if not self.student_id.strip():
            raise ValueError("Student ID cannot be empty.")
        if not self.name.strip():
            raise ValueError("Student Name cannot be empty.")
        if self.age <= 0:
            raise ValueError("Age must be a positive number.")
        if self.grade not in VALID_GRADES:
            raise ValueError(f"Invalid grade '{self.grade}'. Allowed: A, B, C, D, F")

    def update_details(self, name: str, age: int, grade: str) -> None:
        """@brief Updates editable student details and re-validates the record.

        @param name Updated student name.
        @param age Updated student age.
        @param grade Updated letter grade.
        @return None
        @throws ValueError If updated values do not pass validation.
        """
        self.name = name.strip()
        self.age = age
        self.grade = grade.strip().upper()
        self.validate()

    def format_summary(self) -> str:
        """@brief Returns a formatted single-line summary of the student.

        @return Formatted string containing ID, name, age, and grade.
        """
        return f"ID: {self.student_id} | Name: {self.name} | Age: {self.age} | Grade: {self.grade}"