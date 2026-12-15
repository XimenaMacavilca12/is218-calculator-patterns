from .operations import Operations
from .calculation import ArithmeticCalculation
from .commands import CalculateCommand, HistoryCommand

operations = {
    "add": Operations.add,
    "subtract": Operations.subtract,
    "multiply": Operations.multiply,
    "divide": Operations.divide,
}


def main():
    history = []
    while True:
        try:
            parts = input("> ").split()
        except EOFError:
            return
        if not parts:
            continue
        name, *args = parts
        name = name.lower()
        if name in ("exit", "history"):
            if args:
                print(f"{name} takes no arguments.")
                continue
            if name == "exit":
                return
            print("\n".join(HistoryCommand(history).execute()) or "History is empty.")
            continue
        if name not in operations:
            print("Unknown command. Try add, subtract, multiply, divide, history or exit.")
            continue
        if len(args) != 2:
            print(f"Use exactly two numbers for {name}.")
            continue
        try:
            a, b = map(float, args)
        except ValueError:
            print("Invalid number. Try add 5 3.")
            continue
        # For add 5 3, select add, build the calculation, run it and print 8.0.
        calculation = ArithmeticCalculation.create(a, b, operations[name])
        try:
            print(CalculateCommand(calculation, history).execute())
        except ValueError as error:
            print(error)
