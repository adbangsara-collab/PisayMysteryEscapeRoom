from game_system import view_progress, solve_current_puzzle, view_attempts

def main():
    while True:
        print("====================================")
        print("PISAY MYSTERY ESCAPE ROOM")
        print("====================================")
        print("1. View Puzzle Progress")
        print("2. Solve Current Puzzle")
        print("3. View Incorrect Attempts")
        print("4. Exit")
        print("====================================")
        input_choice = input("Enter your choice (1-4): ").strip()

        print()
        if input_choice == "1":
            view_progress()
        elif input_choice == "2":
            solve_current_puzzle()
        elif input_choice == "3":
            view_attempts()
        elif input_choice == "4":
            print("Closing the game. Goodbye!")
            break
        else:
            print("Invalid choice. Only enter a number between 1 and 4.")

if __name__ == "__main__":
    main()