class EscapePuzzle:
    def __init__(self, name, answer):
        self.name = name
        self.answer = answer

class CodeVault(EscapePuzzle):
    def __init__(self, name, answer):
        super().__init__(name, answer)
