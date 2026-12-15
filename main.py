from repository.student_repository import StudentRepository
from services.student_service import StudentService
from ui.cli_app import run_cli
if __name__ == "__main__":
    repo = StudentRepository()
    service = StudentService(repo)
    run_cli(service)
