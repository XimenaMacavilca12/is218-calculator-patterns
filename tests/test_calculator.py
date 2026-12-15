import runpy
import pytest
from calculator.operations import Operations
from calculator.calculation import Calculation, ArithmeticCalculation
from calculator.commands import CalculateCommand, HistoryCommand
from calculator.cli import main


@pytest.mark.parametrize("operation,a,b,expected", [
    (Operations.add, 5, 3, 8),
    (Operations.add, -1.5, 0, -1.5),
    (Operations.subtract, 5, 3, 2),
    (Operations.subtract, 0, -2.5, 2.5),
    (Operations.multiply, -2, 1.5, -3),
    (Operations.multiply, 4, 0, 0),
    (Operations.divide, -5, 2, -2.5),
    (Operations.divide, 0, 0.5, 0),
])
def test_strategy_and_factory(operation, a, b, expected):
    assert operation(a, b) == expected
    calc = ArithmeticCalculation.create(a, b, operation)
    assert isinstance(calc, ArithmeticCalculation)
    assert (calc.a, calc.b) == (a, b)
    assert calc.operation is operation
    assert calc.execute() == expected


def test_abstract_class():
    with pytest.raises(TypeError):
        Calculation(1, 2, Operations.add)


def test_history():
    history = []
    show = HistoryCommand(history)
    assert show.execute() == []
    good = ArithmeticCalculation.create(6, 2, Operations.divide)
    assert CalculateCommand(good, history).execute() == 3
    bad = ArithmeticCalculation.create(6, 0, Operations.divide)
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        CalculateCommand(bad, history).execute()
    show.execute().clear()
    assert show.execute() == ["divide 6 2 = 3.0"]


def test_cli(monkeypatch, capsys):
    lines = iter(["", "history", "oops", "add 1", "add 1 2 3", "multiply x 2",
                  "divide 1 0", "exit 2", "add 5 3", "subtract 5 3",
                  "multiply -2 1.5", "divide 6 3", "history", "exit"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(lines))
    main()
    output = capsys.readouterr().out.splitlines()
    assert output[0] == "History is empty."
    assert "Unknown command" in output[1]
    assert output[2:4] == ["Use exactly two numbers for add."] * 2
    assert "Invalid number" in output[4]
    assert output[5:7] == ["Cannot divide by zero", "exit takes no arguments."]
    assert output[7:] == ["8.0", "2.0", "-3.0", "2.0", "add 5.0 3.0 = 8.0",
                          "subtract 5.0 3.0 = 2.0", "multiply -2.0 1.5 = -3.0",
                          "divide 6.0 3.0 = 2.0"]


def test_entry_and_eof(monkeypatch, capsys):
    def end(prompt):
        raise EOFError
    monkeypatch.setattr("builtins.input", end)
    runpy.run_module("calculator", run_name="__main__")
    assert capsys.readouterr().out == ""
