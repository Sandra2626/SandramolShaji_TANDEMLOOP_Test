class Calculator:
    def __init__(self, a: float, b: float):
        self.a = a
        self.b = b

    def add(self) -> float:
        return self.a + self.b

    def subtract(self) -> float:
        return self.a - self.b

    def multiply(self) -> float:
        return self.a * self.b

    def divide(self) -> float:
        if self.b == 0:
            return "Error: Division by zero"
        return self.a / self.b


if __name__ == "__main__":
    try:
        a = float(input("Enter first number (a): "))
        b = float(input("Enter second number (b): "))
        operation = input("Enter operation (add, subtract, multiply, divide): ").strip().lower()

        calc = Calculator(a, b)

        if operation == "add":
            print("Result:", calc.add())
        elif operation == "subtract":
            print("Result:", calc.subtract())
        elif operation == "multiply":
            print("Result:", calc.multiply())
        elif operation == "divide":
            print("Result:", calc.divide())
        else:
            print("Invalid operation type.")
    except ValueError:
        print("Error: Please enter valid numbers.")
