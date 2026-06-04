import math

# Basic arithmetic operations

def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference between two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Return the quotient of two numbers.

    Raises:
        ValueError: If second number is zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def square(a):
    """Return the square of a number."""
    return a * a


def square_root(a):
    """Return the square root of a number.

    Raises:
        ValueError: If input is negative.
    """
    if a < 0:
        raise ValueError("Cannot calculate square root of a negative number.")
    return math.sqrt(a)


def identify_operation(expression):
    """Identify the mathematical operation requested in the expression.

    Supported formats:
      - a + b
      - a - b
      - a * b
      - a / b
      - square n
      - sqrt n
      - n² or n^2
      - √n
    """
    if not isinstance(expression, str):
        raise ValueError("Expression must be a string.")

    text = expression.strip().lower()
    text = text.replace("×", "*").replace("x", "*")
    text = text.replace("÷", "/")

    if text.startswith("square "):
        value = text.replace("square ", "", 1).strip()
        return "Square", value

    if text.startswith("sqrt "):
        value = text.replace("sqrt ", "", 1).strip()
        return "Square Root", value

    if text.startswith("√"):
        value = text.replace("√", "", 1).strip()
        return "Square Root", value

    if "^2" in text:
        value = text.replace("^2", "", 1).strip()
        return "Square", value

    if text.endswith("²"):
        value = text.replace("²", "", 1).strip()
        return "Square", value

    for symbol, name in [("+", "Addition"), ("-", "Subtraction"), ("*", "Multiplication"), ("/", "Division")]:
        if symbol in text:
            parts = text.split(symbol)
            if len(parts) == 2:
                left, right = parts[0].strip(), parts[1].strip()
                return name, (left, right)

    raise ValueError("Unsupported expression format. Please enter a valid operation.")
