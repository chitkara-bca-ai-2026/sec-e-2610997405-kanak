import os

FILENAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "notes.txt")


def write_notes(filename, content):
    with open(filename, "w") as file:
        file.write(content)
    print(f"\n[SUCCESS] Notes successfully saved to '{os.path.basename(filename)}'.")


def read_notes(filename):
    if not os.path.exists(filename):
        return "No notes file exists yet. Please write some notes first."
    with open(filename, "r") as file:
        return file.read()


print("=" * 45)
print("STUDENT NOTES MANAGEMENT SYSTEM".center(45).rstrip())
print("=" * 45)

while True:
    print("\nSelect an operation:")
    print("1. Write / Save Notes")
    print("2. View Saved Notes")
    print("3. Exit")
    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        write_notes(FILENAME, input("Enter notes to save: "))
    elif choice == "2":
        print("\n--- Notes Content (notes.txt) ---")
        print(read_notes(FILENAME))
    elif choice == "3":
        print("\nThank you for using the Notes Management System. Goodbye!")
        break
    else:
        print("\n[ERROR] Invalid choice. Please enter 1-3.")
