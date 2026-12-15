from .calculation import Calculation


class CalculateCommand:
    def __init__(self, calculation: Calculation, history: list[str]):
        self.calculation = calculation
        self.history = history

    def execute(self):
        calc = self.calculation
        # A failed calculation stops here before we change history.
        answer = calc.execute()
        self.history.append(f"{calc.operation.__name__} {calc.a} {calc.b} = {answer}")
        return answer


class HistoryCommand:
    def __init__(self, history: list[str]):
        self.history = history

    def execute(self):
        return self.history.copy()
