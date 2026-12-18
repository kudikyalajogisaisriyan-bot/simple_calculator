from decimal import Decimal, DecimalException


def calculate(a, op, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b
    raise ValueError("Choose +, -, * or /.")


def read_number(prompt):
    while True:
        try:
            number = Decimal(input(prompt))
            if number.is_finite():
                return number
        except DecimalException:
            pass
        print("Enter a valid number.")


def main():
    while True:
        a = read_number("First number: ")
        op = input("Operator (+, -, *, /): ").strip()
        b = read_number("Second number: ")
        try:
            print("Result:", calculate(a, op, b))
        except ValueError as error:
            print(error)
        except DecimalException:
            print("Result outside the supported range.")
        if input("Calculate again? (y/n) ").strip().lower() not in ("y", "yes"):
            break


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
