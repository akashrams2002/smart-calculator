# Smart Calculator

A beginner-friendly Streamlit calculator app that detects operations and evaluates simple math expressions.

## Features

- Supports addition, subtraction, multiplication, division, square, and square root.
- Identifies the requested operation from user input.
- Displays the entered expression, detected operation, and result.
- Validates input and handles invalid expressions gracefully.

## Project Structure

```
smart_calculator/
│
├── app.py
├── calculator.py
├── requirements.txt
└── README.md
```

## How to Run

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
2. Activate the environment:
   - Windows: `venv\\Scripts\\activate`
   - macOS/Linux: `source venv/bin/activate`
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the app:
   ```bash
   streamlit run app.py
   ```

## Example Inputs

- `10 + 5`
- `20 - 8`
- `4 * 6`
- `12 / 3`
- `square 9`
- `sqrt 25`

## Notes

- Use `square n` or `n²` for square operations.
- Use `sqrt n` or `√n` for square root operations.
