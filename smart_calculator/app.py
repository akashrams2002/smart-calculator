import streamlit as st
from calculator import add, subtract, multiply, divide, square, square_root, identify_operation


def calculate_result(expression):
    """Parse the expression, detect the operation, and compute the result."""
    operation, operands = identify_operation(expression)

    if operation == "Addition":
        a = float(operands[0])
        b = float(operands[1])
        result = add(a, b)
    elif operation == "Subtraction":
        a = float(operands[0])
        b = float(operands[1])
        result = subtract(a, b)
    elif operation == "Multiplication":
        a = float(operands[0])
        b = float(operands[1])
        result = multiply(a, b)
    elif operation == "Division":
        a = float(operands[0])
        b = float(operands[1])
        result = divide(a, b)
    elif operation == "Square":
        value = float(operands)
        result = square(value)
    elif operation == "Square Root":
        value = float(operands)
        result = square_root(value)
    else:
        raise ValueError("Operation not recognized.")

    return operation, result


def main():
    """Streamlit app entry point."""
    st.title("Smart Calculator")

    st.sidebar.header("Supported Operations")
    st.sidebar.write("- Addition: a + b")
    st.sidebar.write("- Subtraction: a - b")
    st.sidebar.write("- Multiplication: a * b")
    st.sidebar.write("- Division: a / b")
    st.sidebar.write("- Square: square n or n²")
    st.sidebar.write("- Square Root: sqrt n or √n")

    st.sidebar.header("Example Inputs")
    st.sidebar.write("- 10 + 5")
    st.sidebar.write("- 20 - 8")
    st.sidebar.write("- 4 * 6")
    st.sidebar.write("- 12 / 3")
    st.sidebar.write("- square 9")
    st.sidebar.write("- sqrt 25")

    expression = st.text_input("Enter a mathematical expression", "")
    calculate_button = st.button("Calculate")

    if calculate_button:
        if not expression.strip():
            st.error("Please enter a mathematical expression.")
            return

        try:
            operation, result = calculate_result(expression)
            st.success(f"Detected Operation: {operation}")
            st.write("**Entered Expression:**", expression)
            st.write("**Result:**", result)
        except ValueError as error:
            st.error(f"Invalid input: {error}")
        except Exception:
            st.error("An error occurred while calculating. Please check the expression.")


if __name__ == "__main__":
    main()
