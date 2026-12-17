students = {
    "101": {"Name": "Aman", "Marks": [85, 90, 78]},
    "102": {"Name": "Riya", "Marks": [92, 88, 95]},
    "103": {"Name": "Karan", "Marks": [74, 80, 82]},
}


def calculate_results(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average


def display_student(roll, student):
    total, average = calculate_results(student["Marks"])
    print(f"Roll No: {roll:<4} | Name: {student['Name']:<10} | Marks: {student['Marks']} "
          f"| Total: {total} | Average: {average:.2f}%")


def add_student(records, roll, name, marks):
    if roll in records:
        print(f"[ERROR] Roll Number '{roll}' already exists.")
    else:
        records[roll] = {"Name": name, "Marks": marks}
        print(f"[SUCCESS] Student '{name}' (Roll No: {roll}) added successfully.")


print("=" * 45)
print("STUDENT RECORDS MANAGEMENT SYSTEM".center(45).rstrip())
print("=" * 45)

while True:
    print("\nSelect an operation:")
    print("1. Display All Students")
    print("2. Add New Student")
    print("3. Search Student")
    print("4. Exit")
    choice = input("\nEnter choice (1-4): ").strip()

    if choice == "1":
        print("\n--- All Student Records ---")
        for roll, student in students.items():
            display_student(roll, student)
        print(f"Total Students: {len(students)}")
    elif choice == "2":
        print("\n--- Add New Student ---")
        roll = input("Enter Roll Number: ").strip()
        name = input("Enter Student Name: ").strip()
        print("Enter marks for 3 subjects:")
        marks = []
        for i in range(1, 4):
            text = input(f"  Subject {i}: ").strip()
            while not (text.isdecimal() and int(text) <= 100):
                text = input(f"  Enter 0-100 for Subject {i}: ").strip()
            marks.append(int(text))
        add_student(students, roll, name, marks)
    elif choice == "3":
        roll = input("\nEnter Roll Number to search: ").strip()
        student = students.get(roll)
        if student:
            print("\n[RECORD FOUND]")
            display_student(roll, student)
        else:
            print(f"\n[ERROR] No student found with Roll Number '{roll}'.")
    elif choice == "4":
        print("\nThank you for using the Student Records System. Goodbye!")
        break
    else:
        print("\n[ERROR] Invalid choice. Please enter 1-4.")
