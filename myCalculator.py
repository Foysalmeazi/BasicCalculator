import os

history_file = "history.txt"

class Calculator:
    def __init__(self):
        self.history = self.load_history()

    def load_history(self):
        data = []
        try:
            with open(history_file, 'r') as file:
                for line in file:
                    line = line.strip()
                    if line:
                        data.append(line)
        except FileNotFoundError:
            return data
        return data

    def save_history(self):
        with open(history_file, 'w') as file:
            for item in self.history:
                file.write(item + '\n')

    def get_input(self, msg):
        while True:
            try:
                return float(input(msg))
            except ValueError:
                print("Invalid input. Enter a valid number.")

    def add(self, a, b): return a + b
    def subtract(self, a, b): return a - b
    def multiply(self, a, b): return a * b

    def divide(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            print("Error: Cannot divide by zero")
            return None

    def calculate(self, choice):
        a = self.get_input("Enter first number: ")
        b = self.get_input("Enter second number: ")

        if choice == '1': result, op = self.add(a, b), "+"
        elif choice == '2': result, op = self.subtract(a, b), "-"
        elif choice == '3': result, op = self.multiply(a, b), "*"
        elif choice == '4': result, op = self.divide(a, b), "/"
        else:
            print("Invalid option")
            return

        if result is not None:
            result = round(result, 2)
            output = f"{a} {op} {b} = {result}"
            print("\nResult:", output)
            self.history.append(output)

    def display_history(self):
        if not self.history:
            print("No history available.")
            return

        print("\n--- History ---")
        for item in self.history:
            print(item)
        print("--------------")

    

    def clear_history(self):
        self.history = []
        print("History cleared.")


def main():
    calc = Calculator()

    print("=== SIMPLE CONTINUOUS CALCULATOR ===")
    print("Commands:")
    print("h = history | c = clear history | exit = quit\n")

    while True:
        first = input("Enter first number: ")

        if first.lower() == 'exit':
            calc.save_history()
            print("Goodbye!")
            break

        if first.lower() == 'h':
            calc.display_history()
            continue

        if first.lower() == 'c':
            calc.clear_history()
            continue

        try:
            a = float(first)
        except ValueError:
            print("Invalid number")
            continue

        op = input("Enter operator (+, -, *, /): ")

        if op.lower() == 'exit':
            calc.save_history()
            print("Goodbye!")
            break

        if op.lower() == 'h':
            calc.display_history()
            continue

        if op.lower() == 'c':
            calc.clear_history()
            continue

        second = input("Enter second number: \n")

        if second.lower() == 'exit':
            calc.save_history()
            print("Goodbye!")
            break

        if second.lower() == 'h':
            calc.display_history()
            continue

        if second.lower() == 'c':
            calc.clear_history()
            continue

        try:
            b = float(second)
        except ValueError:
            print("Invalid number")
            continue

        # calculation
        if op == '+':
            result = calc.add(a, b)
        elif op == '-':
            result = calc.subtract(a, b)
        elif op == '*':
            result = calc.multiply(a, b)
        elif op == '/':
            result = calc.divide(a, b)
        else:
            print("You Entered Invalid operator")
            continue

        if result is not None:
            result = round(result, 2)
            output = f"{a} {op} {b} = {result}"
            print("Result:", output)
            calc.history.append(output)
            print("\n")


if __name__ == "__main__":
    main()
