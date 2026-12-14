from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]

def run_puzzle(puzzle):
    puzzle.display_puzzle()

    user_answer = input("Enter your answer: ")

    is_correct_answer = puzzle.check_answer(user_answer)

    incorrect_attempts = puzzle.get_attempts()
    remaining_attempts = max(0, 3 - incorrect_attempts)

    if is_correct_answer:
        print("Correct! You've solved this puzzle.")
    else:
        print("Incorrect answer.")
        print(f"Incorrect attempts: {incorrect_attempts}")
        print(f"You have {remaining_attempts} remaining attempts.")

        if puzzle.is_locked_out():
            print("You have been locked out of this puzzle due to too many incorrect attempts.")

    return is_correct_answer

def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None

def view_progress():
    print("==== PUZZLE PROGRESS ====")
    found_first_unsolved = False
    num = 1

    for num, puzzle in enumerate(escape_puzzles, start=1):
        if puzzle.get_status():
            status = "SOLVED"
        elif not found_first_unsolved:
            found_first_unsolved = True
            if puzzle.is_locked_out():
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"
        else:
            status = "LOCKED"

        print(f"Puzzle {num}: {puzzle.get_name()} - {status}")

def view_attempts():
    print("==== INCORRECT ATTEMPTS ====")
    total_attempts = 0

    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        total_attempts += attempts
        print(f"{puzzle.get_name()}: {attempts} incorrect attempts")
        total_attempts += attempts
    print("----------------------------")    
    print(f"Total Incorrect Attempts: {total_attempts}")

def solve_current_puzzle():
    current = get_current_puzzle()

    if current is None:
        print("===== ESCAPE SUCCESSFUL! =====")
        print("You have successfully solved all the puzzles!")
        return

    if current.is_locked_out():
        print("===== SECURITY WARNING =====")
        print("This puzzle is locked out because you have reached the maximum number of attempts.")
        return

    result = run_puzzle(current)

    if result:
        next_puzzle = get_current_puzzle()
        if next_puzzle is not None:
            print("===== PUZZLE COMPLETED =====")
            print("The next puzzle is now available.")
        else:
            print("====================================")
            print("        ESCAPE SUCCESSFUL! ")
            print("  You have unlocked the laboratory!")
            print("====================================")
    else:
        print("Returning to main menu...")
