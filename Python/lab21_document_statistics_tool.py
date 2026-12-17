import os

FILENAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "document.txt")


def get_document_statistics(filename):
    with open(filename, "r") as file:
        content = file.read()
    return len(content.splitlines()), len(content.split()), len(content)


def display_document(filename):
    with open(filename, "r") as file:
        for number, line in enumerate(file, start=1):
            print(f"{number:>3} | {line.rstrip()}")


print("=" * 45)
print("DOCUMENT STATISTICS ANALYZER".center(45).rstrip())
print("=" * 45)

while True:
    print("\nSelect an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")
    choice = input("\nEnter choice (1-3): ").strip()

    if choice in ("1", "2") and not os.path.exists(FILENAME):
        print("\n[ERROR] document.txt was not found.")
    elif choice == "1":
        lines, words, chars = get_document_statistics(FILENAME)
        print("\n" + " DOCUMENT REPORT ".center(48, "="))
        print(f"Target File      : document.txt")
        print(f"Total Lines      : {lines}")
        print(f"Total Words      : {words}")
        print(f"Total Characters : {chars}")
        print("=" * 48)
    elif choice == "2":
        print("\n--- Document Preview (document.txt) ---")
        display_document(FILENAME)
    elif choice == "3":
        print("\nThank you for using Document Statistics Analyzer. Goodbye!")
        break
    else:
        print("\n[ERROR] Invalid choice. Please enter 1-3.")
