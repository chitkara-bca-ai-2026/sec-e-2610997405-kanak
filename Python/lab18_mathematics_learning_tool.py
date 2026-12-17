def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


print("=" * 45)
print("MATHEMATICS LEARNING TOOL".center(45).rstrip())
print("=" * 45)

while True:
    print("\nSelect an operation:")
    print("1. Calculate Factorial")
    print("2. Generate Fibonacci Series")
    print("3. Exit")
    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        text = input("Enter a non-negative integer: ").strip()
        if text.isdecimal() and int(text) <= 900:
            n = int(text)
            print(f"\n[RESULT] Factorial of {n} ({n}!) = {factorial(n)}")
        else:
            print("\n[ERROR] Enter a whole number from 0 to 900.")
    elif choice == "2":
        text = input("Enter number of terms to generate: ").strip()
        if text.isdecimal() and 0 < int(text) <= 30:
            terms = int(text)
            series = [fibonacci(i) for i in range(terms)]
            print(f"\n[RESULT] Fibonacci series ({terms} terms): {series}")
        else:
            print("\n[ERROR] Enter a number of terms from 1 to 30.")
    elif choice == "3":
        print("\nThank you for using the Mathematics Learning Tool. Goodbye!")
        break
    else:
        print("\n[ERROR] Invalid choice. Please enter 1-3.")
