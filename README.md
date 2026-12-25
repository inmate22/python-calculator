
# Python Calculator

A command-line calculator developed using Python. The application supports basic arithmetic operations, input validation, exception handling, and persistent calculation history using JSON.

## Features

- Addition, subtraction, multiplication, and division.
- Input validation for numeric values.
- Operator validation.
- Division-by-zero handling.
- Continuous calculations without restarting the application.
- Displays previous calculation history on startup.
- Saves calculation history in a JSON file.
- Unit testing using pytest.

## Technologies Used

- Python 3
- JSON
- Pytest

## Project Structure

```text
python-calculator/
│
├── calculator.py
├── test_calculator.py
├── README.md
├── requirements.txt
├── .gitignore
└── history.json
```

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the project directory

```bash
cd python-calculator
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run the calculator:

```bash
python calculator.py
```

Follow the command-line instructions to perform calculations.

Your previous calculations will be displayed when the application starts.

## Running Tests

Execute the following command:

```bash
pytest
```

The test suite covers arithmetic operations, negative numbers, decimal calculations, and division by zero.

## Future Improvements

- Add an option to clear calculation history.
- Improve history management.
- Separate application logic into modules.
- Improve error handling and user experience.
- Expand test coverage.
