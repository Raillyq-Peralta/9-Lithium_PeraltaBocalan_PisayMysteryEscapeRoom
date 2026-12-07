from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):
    # Initializes the puzzle name and answer for the code vault puzzle.
    def __init__(self):
        super().__init__("Final Security Lock", 5152)

    # Displays the code vault puzzle to the user.
    def display_puzzle(self):
        print("===== FINAL SECURITY LOCK =====\n")
        print("Combine the following clues:\n")
        print("1. Number of letters in the decoded message from Puzzle 1.\n")
        print("2. Original security code from Puzzle 2.\n")
        print("3. Number of puzzles before this vault.\n")
        print("Enter the final four-digit code.\n")

    # Checks and returns a boolean indicating whether the user's answer is correct or not.
    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False

        if user_answer.strip().isdigit() and len(user_answer.strip()) == 4:
            formatted_answer = int(user_answer.strip())

            if self.is_correct(formatted_answer):
                self.mark_solved()
                return True
            else:
                self.record_attempt()
                return False
        else:
            self.record_attempt()
            return False