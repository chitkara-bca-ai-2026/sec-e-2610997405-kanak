import os

FILENAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "report.txt")


def search_keyword(filename, keyword):
    total = 0
    print(f"\n--- Search Results for '{keyword}' ---")
    with open(filename, "r") as file:
        for number, line in enumerate(file, start=1):
            if keyword.lower() in line.lower():
                count = line.lower().count(keyword.lower())
                total += count
                word = "match" if count == 1 else "matches"
                print(f"Line {number:>2} ({count} {word}): {line.rstrip()}")
    if total:
        print(f"\n[FOUND] Total occurrences of '{keyword}': {total}")
    else:
        print(f"[NOT FOUND] No occurrences of '{keyword}'.")


def display_document(filename):
    with open(filename, "r") as file:
        for number, line in enumerate(file, start=1):
            print(f"{number:>2} | {line.rstrip()}")


print("=" * 45)
print("KEYWORD SEARCH UTILITY".center(45).rstrip())
print("=" * 45)

while True:
    print("\nSelect an operation:")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")
    choice = input("\nEnter choice (1-3): ").strip()

    if choice in ("1", "2") and not os.path.exists(FILENAME):
        print("\n[ERROR] report.txt was not found.")
    elif choice == "1":
        keyword = input("Enter keyword to search: ").strip()
        if keyword:
            search_keyword(FILENAME, keyword)
        else:
            print("\n[ERROR] Keyword cannot be empty.")
    elif choice == "2":
        print("\n--- Full Report Document (report.txt) ---")
        display_document(FILENAME)
    elif choice == "3":
        print("\nThank you for using Keyword Search Utility. Goodbye!")
        break
    else:
        print("\n[ERROR] Invalid choice. Please enter 1-3.")
