from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    # Initializes the puzzle name and answer for the logic puzzle.
    def __init__(self):
        super().__init__("Logic Console", 15)

    # Displays the logic puzzle to the user.
    def display_puzzle(self):
        print("===== LOGIC CONSOLE =====\n")
        print("A security code is multiplied by 3, then increased by 12.")
        print("The result is 57.")
        print("What is the original security code?\n")

    # Checks and returns a boolean indicating whether the user's answer is correct or not.
    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False

        try:
            formatted_answer = int(user_answer.strip())
            if self.is_correct(formatted_answer):
                self.mark_solved()
                return True
            else:
                self.record_attempt()
                return False
        except ValueError:
            self.record_attempt()
            return False