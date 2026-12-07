class display_puzzle():
    pass

class CodeVault(EscapePuzzle):
    def __init__(self):
        super().__init__("Final Security Lock", 5152)

    def display_puzzle(self):
        print("=== FINAL SECURITY LOCK ===")
        print()
        print("Combine the following clues:")
        print()
        print("1. Number of letters in the decoded")
        print("message from the Puzzle 1.")
        print()
        print("2. Original security code from the Puzzle 2.")
        print("")
        print("3. Number of puzzles before this vault.")
        print()
        print("Enter the final four-digit code.")
