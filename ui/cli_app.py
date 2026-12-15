from services.student_service import StudentService
def display_menu() -> None:
    print("\n===== Refactored Student Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Check Student Grade (Delegate Demo)")
    print("7. Exit")
def prompt_student_data(ask_id: bool = True) -> tuple:
    student_id = input("Enter Student ID: ").strip() if ask_id else ""
    name = input("Enter Name: ").strip()
    age = int(input("Enter Age: ").strip())
    grade = input("Enter Grade (A/B/C/D/F): ").strip()
    return (student_id, name, age, grade) if ask_id else (name, age, grade)
def run_cli(service: StudentService) -> None:
    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ").strip()
        try:
            if choice == '1':
                service.add_student(*prompt_student_data(ask_id=True))
                print("Student Added Successfully!")
            elif choice == '2':
                students = service.get_all_students()
                print("\n".join(s.format_summary() for s in students) or "No records found.")
            elif choice == '3':
                s = service.search_student(input("Enter Student ID: ").strip())
                print(s.format_summary() if s else "Student Not Found.")
            elif choice == '4':
                sid = input("Enter Student ID to Update: ").strip()
                updated = service.update_student(sid, *prompt_student_data(ask_id=False))
                print("Student Updated Successfully!" if updated else "Student Not Found.")
            elif choice == '5':
                deleted = service.delete_student(input("Enter Student ID to Delete: ").strip())
                print("Student Deleted Successfully!" if deleted else "Student Not Found.")
            elif choice == '6':
                sid = input("Enter Student ID: ").strip()
                print(f"Student Grade: {service.get_student_grade(sid)}")
            elif choice == '7':
                print("Exiting System...")
                break
            else:
                print("Invalid choice! Try again.")
        except (ValueError, LookupError) as err:
            print(f"Error: {err}")
