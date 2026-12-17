def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return a minus b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return a / b, or None if b is zero."""
    if b == 0:
        return None
    return a / b


def modulus(a, b):
    """Return a % b, or None if b is zero."""
    if b == 0:
        return None
    return a % b


def power(base, exp=2):
    """Return base raised to exp (square by default)."""
    if base == 0 and exp < 0:
        return None
    return base ** exp


def format_number(n):
    """Return an int if n has no decimal part, otherwise n."""
    if isinstance(n, float) and n.is_integer():
        return int(n)
    return n


def is_number(text):
    text = text.strip()
    if text.startswith(("-", "+")):
        text = text[1:]
    return text.replace(".", "", 1).isdecimal()


def read_number(prompt):
    text = input(prompt)
    while not is_number(text):
        text = input("Invalid number. " + prompt)
    return float(text)


history = []
operations = {"1": ("+", add), "2": ("-", subtract), "3": ("*", multiply),
              "4": ("/", divide), "5": ("%", modulus)}

print("=" * 55)
print("ENTERPRISE MODULAR UTILITY CALCULATOR".center(55).rstrip())
print("=" * 55)

while True:
    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus / Remainder (%)")
    print("6. Power / Exponentiation (Default: Square)")
    print("7. View Calculation History")
    print("8. Exit")
    choice = input("\nEnter your choice (1-8): ").strip()

    if choice in operations:
        symbol, function = operations[choice]
        a = read_number("Enter first number: ")
        b = read_number("Enter second number: ")
        result = function(a, b)
        if result is None:
            print("\n[ERROR] Cannot divide by zero.")
        else:
            record = f"{format_number(a)} {symbol} {format_number(b)} = {format_number(result)}"
            history.append(record)
            print(f"\n[RESULT] {record}")
    elif choice == "6":
        base = read_number("Enter base number: ")
        text = input("Enter exponent (press Enter for square): ").strip()
        while text and not is_number(text):
            text = input("Invalid number. Enter exponent: ").strip()
        exp = float(text) if text else 2
        result = power(base, float(text)) if text else power(base)
        if result is None:
            print("\n[ERROR] Zero cannot be raised to a negative power.")
        else:
            record = f"{format_number(base)} ^ {format_number(exp)} = {format_number(result)}"
            history.append(record)
            print(f"\n[RESULT] {record}")
    elif choice == "7":
        print("\n--- Calculation History ---")
        if not history:
            print("No calculations performed yet.")
        for number, record in enumerate(history, 1):
            print(f"{number}. {record}")
    elif choice == "8":
        print("\nThank you for using the Utility Calculator. Goodbye!")
        break
    else:
        print("\n[ERROR] Invalid choice. Please enter 1-8.")
