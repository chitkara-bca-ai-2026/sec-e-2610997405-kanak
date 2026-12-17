import os

FILENAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "student_marks.txt")


def store_student(filename, name, marks):
    with open(filename, "a") as file:
        file.write(f"{name},{marks}\n")
    print(f"\n[SUCCESS] Record for '{name}' ({marks} marks) stored successfully.")


def display_and_calculate_average(filename):
    if not os.path.exists(filename):
        print("\n[ERROR] No records file found.")
        return
    names, marks_list = [], []
    with open(filename, "r") as file:
        for line in file:
            if line.strip():
                name, marks = line.strip().rsplit(",", 1)
                names.append(name)
                marks_list.append(int(marks))
    if not marks_list:
        print("\n[INFO] No records stored yet.")
        return
    total_marks = sum(marks_list)
    average = total_marks / len(marks_list)
    print("\n" + " STUDENT MARKS LEDGER ".center(52, "="))
    print(f"{'No.':<6}{'Student Name':<21}Marks Obtained")
    print("-" * 52)
    for number, (name, marks) in enumerate(zip(names, marks_list), 1):
        print(f"{number:<6}{name:<21}{marks}")
    print("=" * 52)
    print(f"Total Students : {len(marks_list)}")
    print(f"Total Marks    : {total_marks}")
    print(f"Class Average  : {average:.2f}")
    print("=" * 52)


print("=" * 45)
print("STUDENT MARKS FILE HANDLING TOOL".center(45).rstrip())
print("=" * 45)

while True:
    print("\nSelect an operation:")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")
    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        display_and_calculate_average(FILENAME)
    elif choice == "2":
        name = input("Enter Student Name: ").strip()
        text = input("Enter Marks (0-100): ").strip()
        if name and text.isdecimal() and int(text) <= 100:
            store_student(FILENAME, name, int(text))
        else:
            print("\n[ERROR] Enter a name and marks from 0 to 100.")
    elif choice == "3":
        print("\nThank you for using Student Marks Tool. Goodbye!")
        break
    else:
        print("\n[ERROR] Invalid choice. Please enter 1-3.")
