from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
    # Initializes the puzzle name and answer for the cipher puzzle.
    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")

    # Displays the cipher puzzle to the user.
    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====\n")
        print("Decode the encrypted message:")
        print("QJTBZ\n")
        print("Hint: Move each letter one position backward in the alphabet.\n")

    # Checks and returns a boolean indicating whether the user's answer is correct or not.
    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False

        formatted_answer = user_answer.strip().upper()
        if self.is_correct(formatted_answer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False