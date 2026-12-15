# CLI Calculator

Use Python 3.12 or newer. From the project folder on macOS or Linux, run these commands in the terminal.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m calculator
```

## Example session

```text
> add 5 3
8.0
> subtract 5 3
2.0
> multiply -2 1.5
-3.0
> divide 6 3
2.0
> divide 4 0
Cannot divide by zero
> history
add 5.0 3.0 = 8.0
subtract 5.0 3.0 = 2.0
multiply -2.0 1.5 = -3.0
divide 6.0 3.0 = 2.0
> exit
```

## Testing

After exit, run the same check used by GitHub Actions.

```bash
python -m pytest --cov=calculator --cov-report=term-missing --cov-fail-under=100
```

Only the abstract execute() placeholder is excluded because it has no working logic. The tests run the actual entry point with simulated end-of-input.

[Calculator tests · successful GitHub Actions run #2](https://github.com/XimenaMacavilca12/is218-calculator-patterns/actions/runs/49448980411)

## How the methods and patterns work

- Static methods like Operations.add need only the two numbers.
- The Factory is Calculation.create(), a class method. Calling ArithmeticCalculation.create() makes cls refer to ArithmeticCalculation, so it builds that type of object.
- ArithmeticCalculation.execute() is an instance method. It uses self to access the two numbers and the operation saved on that object.
- Strategy means choosing how to do the math. The CLI looks up the function by name. Subtraction, multiplication and division take the same two inputs as addition, so execute() can call any of them the same way.
- Command means representing an action with an object. CalculateCommand runs the calculation before saving it, so errors leave history alone. HistoryCommand returns a copy.

## Object-oriented programming

- Encapsulation keeps the numbers and operation together in a calculation. Clearing the list returned by HistoryCommand.execute() leaves the original list alone.
- Abstraction means Calculation requires execute() while leaving the arithmetic to a concrete implementation.
- Inheritance lets ArithmeticCalculation reuse create() and the constructor from Calculation.
- Polymorphism lets CalculateCommand call execute() on different Calculation implementations that follow the same contract.
- Composition means the command holds a calculation, and the calculation holds a function.

## SOLID

- Single responsibility means the CLI handles input and output while Operations handles arithmetic.
- Open/closed means a new two-number function can be registered in the CLI dictionary while the existing calculation and command execution stay the same.
- Liskov substitution means a replacement calculation must still return a number or raise an appropriate error, so the command can safely use it.
- Interface segregation keeps the required calculation behavior small. Only execute() is abstract. A calculation never needs to handle terminal input.
- Dependency inversion means CalculateCommand accepts a Calculation and the calculation receives an operation. Neither depends on a specific arithmetic choice.
