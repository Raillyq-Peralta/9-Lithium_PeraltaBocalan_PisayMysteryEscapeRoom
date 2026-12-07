from abc import ABC, abstractmethod

class EscapePuzzle(ABC):
    def __init__(self, puzzle_name, answer):
        self.puzzle_name = puzzle_name
        self.__answer = answer
        self.__solved = False
        self.__attempts = 0

    # Returns a boolean indicating whether the puzzle has been solved or not
    def get_status(self):
        return self.__solved

    # Returns the number of attempts made to solve the puzzle
    def get_attempts(self):
        return self.__attempts

    # Compares the user's answer with the correct answer and returns a boolean indicating whether they match
    def is_correct(self, user_answer):
        return user_answer == self.__answer

    # Marks the puzzle as solved by setting the __solved attribute to True
    def mark_solved(self):
        self.__solved = True

    # Increments the number of attempts made to solve the puzzle by 1, up to a maximum of 3 attempts
    def record_attempt(self):
        if self.__attempts < 3:
            self.__attempts += 1

    # Returns a boolean indicating whether the puzzle is locked out due to too many incorrect attempts
    def is_locked_out(self):
        if self.__solved == False and self.__attempts >= 3:
            return True
        else:
            return False

    # An abstract method that displays the puzzle to the user.
    @abstractmethod
    def display_puzzle(self):
        pass

    # An abstract method that checks the user's answer to the puzzle and returns a boolean indicating whether it is correct or not.
    @abstractmethod
    def check_answer(self, user_answer):
        pass