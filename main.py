from game_system import run_puzzle, get_current_puzzle, view_progress, view_attempts, solve_current_puzzle

def main():
    while True:
        print("====================================")
        print("      PISAY MYSTERY ESCAPE ROOM     ")
        print("====================================")
        print("1. View Puzzle Progress")
        print("2. Solve Current Puzzle")
        print("3. View Incorrect Attempts")
        print("4. Exit Game")
        print("====================================")
        try:
            choice = int(input("Enter your choice: ").replace(" ", ""))
        except ValueError:
            print("====================================")
            print("           INVALID CHOICE           ")
            print("====================================\n\n")
            continue

        if choice == 1:
            view_progress()
        elif choice == 2:
            solve_current_puzzle()
        elif choice == 3:
            view_attempts()
        elif choice == 4:
            print("====================================")
            print("        THANK YOU FOR PLAYING       ")
            print("====================================")
            break
        else:
            print("====================================")
            print("           INVALID CHOICE           ")
            print("====================================\n\n")
            continue

if __name__ == "__main__":
    main()