from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):
    def __init__(self):
        super().__init__("Final Security Lock", "5152")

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

    def check_answer(self, user_answer):
        if self.is_locked_out() or self.get_status():
            return False 

        cleaned_answer = user_answer.strip()

        if len(cleaned_answer) == 4 and cleaned_answer.isdigit():
            if self.is_correct(cleaned_answer):
                self.mark_solved()
                return True
            else:
                self.record_attempt()
                return False
        else:
            self.record_attempt
            return False