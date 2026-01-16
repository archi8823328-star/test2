#!/usr/bin/env python3
"""Simple calculator with basic arithmetic operations."""


def add(a, b):
    """Add two numbers."""
    return a + b


def subtract(a, b):
    """Subtract b from a."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def calculate(a, operator, b):
    """Perform calculation based on operator."""
    operations = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide,
    }

    if operator not in operations:
        raise ValueError(f"Unknown operator: {operator}")

    return operations[operator](a, b)


def main():
    """Main function for interactive calculator."""
    print("Simple Calculator")
    print("Supported operations: +, -, *, /")
    print("Enter 'q' to quit\n")

    while True:
        try:
            user_input = input("Enter expression (e.g., 2 + 3): ").strip()

            if user_input.lower() == 'q':
                print("Goodbye!")
                break

            parts = user_input.split()
            if len(parts) != 3:
                print("Please enter in format: number operator number")
                continue

            a = float(parts[0])
            operator = parts[1]
            b = float(parts[2])

            result = calculate(a, operator, b)
            print(f"Result: {result}\n")

        except ValueError as e:
            print(f"Error: {e}\n")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
