# Smart Calculator Design Specification

## Architecture

The application shall follow a modular design.

## Components

### app.py

Responsibilities:

- Render Streamlit UI
- Accept user input
- Allow operation selection
- Display calculation results
- Display error messages

### calculator.py

Responsibilities:

- Perform mathematical operations
- Contain business logic
- Return results to app.py

## Functions

### add(a, b)

Returns the sum of two numbers.

### subtract(a, b)

Returns the difference between two numbers.

### multiply(a, b)

Returns the product of two numbers.

### divide(a, b)

Returns the quotient of two numbers.

### square(a)

Returns the square of a number.

### square_root(a)

Returns the square root of a number.

## Data Flow

User Input
↓
app.py
↓
calculator.py
↓
Result
↓
app.py
↓
Display Output