import csv
import os

FILENAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students_data.csv")


def print_table(title, rows):
    print("\n" + f" {title} ".center(52, "="))
    print(f"{'Roll No':<12}{'Name':<17}{'Subject':<14}Marks")
    print("-" * 52)
    for row in rows:
        print(f"{row['RollNo']:<12}{row['Name']:<17}{row['Subject']:<14}{row['Marks']}")
    print("=" * 52)


def read_all_students(filename):
    with open(filename, "r", newline="") as file:
        rows = list(csv.DictReader(file))
    print_table("ALL ENROLLED STUDENTS", rows)
    print(f"Total Records: {len(rows)}")


def filter_students_above_threshold(filename, threshold=50):
    with open(filename, "r", newline="") as file:
        rows = [row for row in csv.DictReader(file) if int(row["Marks"]) > threshold]
    print_table(f"STUDENTS WITH MARKS > {threshold}", rows)
    print(f"Qualified Students Count: {len(rows)}")


print("=" * 45)
print("STUDENT RESULT ANALYSIS SYSTEM".center(45).rstrip())
print("=" * 45)

while True:
    print("\nSelect an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")
    choice = input("\nEnter choice (1-3): ").strip()

    if choice in ("1", "2") and not os.path.exists(FILENAME):
        print("\n[ERROR] students_data.csv was not found.")
    elif choice == "1":
        read_all_students(FILENAME)
    elif choice == "2":
        filter_students_above_threshold(FILENAME)
    elif choice == "3":
        print("\nThank you for using Student Result Analysis System. Goodbye!")
        break
    else:
        print("\n[ERROR] Invalid choice. Please enter 1-3.")
