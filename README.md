# 🧮 Desktop Calculator

A powerful yet simple command-line calculator application built with Python. Perfect for quick calculations with a clean, user-friendly interface and built-in testing to ensure reliability.

## ✨ Features

- **Six Core Operations**: Addition, Subtraction, Multiplication, Division, Power, and Modulo
- **Automated Testing**: Built-in test suite with 15+ test cases that run automatically
- **Error Protection**: Smart error handling prevents crashes from invalid operations
- **Input Validation**: Ensures only valid numbers are processed
- **Interactive Menu**: Easy-to-use command-line interface
- **Zero Dependencies**: Uses only Python standard library

## 📁 Project Structure

```
DesktopCalculator/
├── venv/             # Python virtual environment
├── calculator.py     # Main application script
└── README.md         # Project documentation
```

## 🚀 Quick Start

### Prerequisites

- Python 3.6 or higher installed on your system
- VS Code (recommended) or any text editor/IDE

### Installation & Setup

1. **Open Terminal in VS Code**
   - Open the `DesktopCalculator` folder in VS Code
   - Open integrated terminal (`Ctrl+`` or `View > Terminal`)

2. **Create Virtual Environment**

   **On Windows:**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   **On macOS/Linux:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

   You should see `(venv)` appear in your terminal prompt.

3. **Run the Calculator**
   ```bash
   python calculator.py
   ```

## 💡 How to Use

### First Run

When you start the calculator, it automatically runs a comprehensive test suite:

```
Welcome to Desktop Calculator!

Running initial tests to verify calculator is working...

==================================================
Running Calculator Tests
==================================================
✓ PASS: add(5, 3) = 8
✓ PASS: add(-2, 7) = 5
✓ PASS: subtract(10, 4) = 6
✓ PASS: multiply(6, 7) = 42
✓ PASS: divide(20, 4) = 5
✓ PASS: power(2, 3) = 8
✓ PASS: modulo(17, 5) = 2
...

Tests Passed: 15
Tests Failed: 0

✓ All tests passed! Calculator is ready to use.
```

### Calculator Menu

After tests pass, you'll see the main menu:

```
==================================================
Desktop Calculator
==================================================
Operations:
  1. Addition (+)
  2. Subtraction (-)
  3. Multiplication (*)
  4. Division (/)
  5. Power (^)
  6. Modulo (%)
  7. Run Tests
  8. Exit
==================================================
```

### Example Calculations

**Addition Example:**
```
Select operation (1-8): 1
Enter first number: 25
Enter second number: 17

Result: 25.0 + 17.0 = 42.0
```

**Division Example:**
```
Select operation (1-8): 4
Enter first number: 100
Enter second number: 4

Result: 100.0 ÷ 4.0 = 25.0
```

**Power Example:**
```
Select operation (1-8): 5
Enter first number: 2
Enter second number: 10

Result: 2.0 ^ 10.0 = 1024.0
```

## 🧪 Testing

The calculator includes a robust automated testing system that validates all functionality.

### Test Coverage

- ✅ **Basic Arithmetic**: Addition, subtraction, multiplication, division
- ✅ **Advanced Operations**: Power calculations, modulo operations
- ✅ **Edge Cases**: Negative numbers, zero values, decimal numbers
- ✅ **Error Handling**: Division by zero, modulo by zero
- ✅ **15 Total Test Cases**: Comprehensive coverage of all operations

### Running Tests Manually

You can run tests anytime by:
1. Selecting option `7` from the main menu, OR
2. Running the script (tests run automatically on startup)

### Test Output

Tests provide clear feedback:
- `✓ PASS` - Test succeeded
- `✗ FAIL` - Test failed (with expected vs actual values)
- `✗ ERROR` - Exception occurred during test

## 🛡️ Error Handling

The calculator intelligently handles common errors:

| Error Type | Handling |
|------------|----------|
| Division by zero | Displays error message: "Cannot divide by zero" |
| Modulo by zero | Displays error message: "Cannot perform modulo with zero" |
| Invalid number input | Prompts user to enter valid number |
| Invalid menu choice | Asks user to select option 1-8 |

## 🔧 Technical Details

### Calculator Class Methods

```python
Calculator.add(a, b)       # Returns a + b
Calculator.subtract(a, b)  # Returns a - b
Calculator.multiply(a, b)  # Returns a * b
Calculator.divide(a, b)    # Returns a / b (raises ValueError if b=0)
Calculator.power(a, b)     # Returns a ** b
Calculator.modulo(a, b)    # Returns a % b (raises ValueError if b=0)
```

### Key Functions

- `run_tests()` - Executes automated test suite
- `display_menu()` - Shows calculator operations menu
- `get_number_input()` - Validates and retrieves numeric input
- `main()` - Main application loop

## 🔨 Extending the Calculator

Want to add new operations? Follow these steps:

1. **Add Method to Calculator Class**
   ```python
   def square_root(self, a):
       if a < 0:
           raise ValueError("Cannot calculate square root of negative number")
       return a ** 0.5
   ```

2. **Add Test Cases**
   ```python
   ("square_root", 16, None, 4),
   ("square_root", 25, None, 5),
   ```

3. **Update Menu**
   ```python
   print("  7. Square Root (√)")
   print("  8. Run Tests")
   print("  9. Exit")
   ```

4. **Handle in Main Loop**
   ```python
   elif choice == "7":
       num1 = get_number_input("Enter number: ")
       result = calc.square_root(num1)
       print(f"\nResult: √{num1} = {result}")
   ```

## 📝 Dependencies

**None!** This calculator uses only Python's standard library:
- No `pip install` required
- No external packages needed
- Works out of the box with Python 3.6+

## 🐛 Troubleshooting

**Problem:** `python: command not found`
- **Solution**: Try `python3` instead of `python`

**Problem:** Virtual environment won't activate on Windows
- **Solution**: Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` in PowerShell

**Problem:** Calculator shows failed tests
- **Solution**: Check your Python version (`python --version`). Requires 3.6+

## 📄 License

This project is open source and available for educational and personal use.

## 🤝 Contributing

Feel free to fork, modify, and enhance this calculator for your own projects!

## 📧 Support

If you encounter issues or have questions, please review the troubleshooting section or check your Python installation.

---

**Happy Calculating! 🎉**

Made with ❤️ using Python