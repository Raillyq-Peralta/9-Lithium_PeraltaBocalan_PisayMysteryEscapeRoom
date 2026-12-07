from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

# Initializes the puzzles
cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

# Initalizes the list of escape puzzles in the order they must be solved
escape_puzzles = [cipher_terminal, logic_console, final_vault]

# Runs the puzzle by displaying it to the user and checking their answer. Returns a boolean indicating whether the user's answer was correct or not.
def run_puzzle(puzzle):
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")
    is_solved = puzzle.check_answer(user_answer)

    if is_solved:
        print("\nCorrect! You've solved the puzzle.")
    else:
        print("\nIncorrect answer. Please try again.")
        print(f"Incorrect Attempts: {puzzle.get_attempts()}")
        print(f"Remaining Attempts: {3 - puzzle.get_attempts()}")
        if puzzle.is_locked_out():
            print("\nSECURITY WARNING:You have been locked out of this puzzle due to too many incorrect attempts.\n")

    return is_solved

# Returns the current puzzle that is available to be solved, or None if all puzzles have been solved.
def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None

# Displays the progress of the puzzles.
def view_progress():
    iteration = 0
    print("===== PUZZLE PROGRESS =====\n")
    for puzzle in escape_puzzles:
        if puzzle.get_status():
            status = "SOLVED"
        elif puzzle.is_locked_out():
            status = "SECURITY LOCKED"
        elif get_current_puzzle() == puzzle:
            status = "AVAILABLE"
        else:
            status = "LOCKED"

        iteration += 1
        print(f"{iteration}. {puzzle.puzzle_name} - {status}")

# Displays the number of incorrect attempts for each puzzle and the total number of incorrect attempts across all puzzles.
def view_attempts():
    total_attempts = 0
    print("===== INCORRECT ATTEMPTS =====\n")
    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        total_attempts += attempts
        print(f"{puzzle.puzzle_name}: {attempts}")

    print("\n----------------------------")
    print(f"Total Incorrect Attempts: {total_attempts}\n")

# Outputs a message indicating that the user has successfully solved all puzzles and unlocked the laboratory, or a message indicating that the user has been locked out of the current puzzle due to too many incorrect attempts.
def solve_current_puzzle():
    current_puzzle = get_current_puzzle()
    if current_puzzle is None:
        print("====================================")
        print("         ESCAPE SUCCESSFUL!         ")
        print("  You have unlocked the laboratory! ")
        print("====================================")
        exit()
    elif current_puzzle.is_locked_out():
        print("\nSECURITY WARNING: You have been locked out of this puzzle due to too many incorrect attempts.\n")
    else:
        if run_puzzle(current_puzzle):
            next_puzzle = get_current_puzzle()
            if next_puzzle is None:
                print("====================================")
                print("         ESCAPE SUCCESSFUL!         ")
                print("  You have unlocked the laboratory! ")
                print("====================================")
                exit()
            else:
                print(f"{next_puzzle.puzzle_name} is now AVAILABLE.")
        else:
            print("Returning to menu...")