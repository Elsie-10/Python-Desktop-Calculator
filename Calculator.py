"""
Desktop Calculator Application
A simple command-line calculator with basic arithmetic operations
"""

class Calculator:
    """Calculator class with basic arithmetic operations"""
    
    def add(self, a, b):
        """Add two numbers"""
        return a + b
    
    def subtract(self, a, b):
        """Subtract b from a"""
        return a - b
    
    def multiply(self, a, b):
        """Multiply two numbers"""
        return a * b
    
    def divide(self, a, b):
        """Divide a by b"""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    def power(self, a, b):
        """Raise a to the power of b"""
        return a ** b
    
    def modulo(self, a, b):
        """Return remainder of a divided by b"""
        if b == 0:
            raise ValueError("Cannot perform modulo with zero")
        return a % b


def run_tests():
    """Run automated tests for the calculator"""
    print("=" * 50)
    print("Running Calculator Tests")
    print("=" * 50)
    
    calc = Calculator()
    tests_passed = 0
    tests_failed = 0
    
    # Test cases: (operation, a, b, expected_result)
    test_cases = [
        ("add", 5, 3, 8),
        ("add", -2, 7, 5),
        ("add", 0, 0, 0),
        ("subtract", 10, 4, 6),
        ("subtract", 5, 10, -5),
        ("multiply", 6, 7, 42),
        ("multiply", -3, 4, -12),
        ("divide", 20, 4, 5),
        ("divide", 15, 3, 5),
        ("power", 2, 3, 8),
        ("power", 5, 2, 25),
        ("modulo", 17, 5, 2),
        ("modulo", 20, 6, 2),
    ]
    
    for operation, a, b, expected in test_cases:
        try:
            method = getattr(calc, operation)
            result = method(a, b)
            if result == expected:
                print(f"✓ PASS: {operation}({a}, {b}) = {result}")
                tests_passed += 1
            else:
                print(f"✗ FAIL: {operation}({a}, {b}) = {result}, expected {expected}")
                tests_failed += 1
        except Exception as e:
            print(f"✗ ERROR: {operation}({a}, {b}) raised {type(e).__name__}: {e}")
            tests_failed += 1
    
    # Test error handling
    print("\nTesting Error Handling:")
    try:
        calc.divide(10, 0)
        print("✗ FAIL: divide(10, 0) should raise ValueError")
        tests_failed += 1
    except ValueError as e:
        print(f"✓ PASS: divide(10, 0) correctly raised ValueError: {e}")
        tests_passed += 1
    
    try:
        calc.modulo(10, 0)
        print("✗ FAIL: modulo(10, 0) should raise ValueError")
        tests_failed += 1
    except ValueError as e:
        print(f"✓ PASS: modulo(10, 0) correctly raised ValueError: {e}")
        tests_passed += 1
    
    # Summary
    print("\n" + "=" * 50)
    print(f"Tests Passed: {tests_passed}")
    print(f"Tests Failed: {tests_failed}")
    print(f"Total Tests: {tests_passed + tests_failed}")
    print("=" * 50)
    
    return tests_failed == 0


def display_menu():
    """Display calculator menu"""
    print("\n" + "=" * 50)
    print("Desktop Calculator")
    print("=" * 50)
    print("Operations:")
    print("  1. Addition (+)")
    print("  2. Subtraction (-)")
    print("  3. Multiplication (*)")
    print("  4. Division (/)")
    print("  5. Power (^)")
    print("  6. Modulo (%)")
    print("  7. Run Tests")
    print("  8. Exit")
    print("=" * 50)


def get_number_input(prompt):
    """Get a valid number from user"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def main():
    """Main calculator application loop"""
    calc = Calculator()
    
    while True:
        display_menu()
        choice = input("\nSelect operation (1-8): ").strip()
        
        if choice == "8":
            print("\nThank you for using Desktop Calculator. Goodbye!")
            break
        
        if choice == "7":
            run_tests()
            continue
        
        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Invalid choice. Please select 1-8.")
            continue
        
        # Get numbers from user
        num1 = get_number_input("Enter first number: ")
        num2 = get_number_input("Enter second number: ")
        
        try:
            if choice == "1":
                result = calc.add(num1, num2)
                print(f"\nResult: {num1} + {num2} = {result}")
            elif choice == "2":
                result = calc.subtract(num1, num2)
                print(f"\nResult: {num1} - {num2} = {result}")
            elif choice == "3":
                result = calc.multiply(num1, num2)
                print(f"\nResult: {num1} × {num2} = {result}")
            elif choice == "4":
                result = calc.divide(num1, num2)
                print(f"\nResult: {num1} ÷ {num2} = {result}")
            elif choice == "5":
                result = calc.power(num1, num2)
                print(f"\nResult: {num1} ^ {num2} = {result}")
            elif choice == "6":
                result = calc.modulo(num1, num2)
                print(f"\nResult: {num1} % {num2} = {result}")
        except ValueError as e:
            print(f"\nError: {e}")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    # Run tests first to verify everything works
    print("Welcome to Desktop Calculator!")
    print("\nRunning initial tests to verify calculator is working...\n")
    
    if run_tests():
        print("\n✓ All tests passed! Calculator is ready to use.\n")
        input("Press Enter to start the calculator...")
        main()
    else:
        print("\n✗ Some tests failed. Please check the implementation.")