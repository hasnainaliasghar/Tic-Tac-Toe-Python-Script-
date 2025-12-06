from game import PlayGame

board = PlayGame()
turn = 0   # 0 = Player 1 (X), 1 = Player 2 (O)

while True:
    board.display()

    choice = input(f"Player {turn + 1}'s turn (0-8, or 'q' to quit): ")

    if choice.lower() == "q":
        print("Game ended.")
        break

    if not choice.isdigit():
        print("Enter a number!")
        continue

    pos = int(choice)

    if pos < 0 or pos > 8:
        print("Invalid spot! Choose 0-8.")
        continue

    symbol = "X" if turn == 0 else "O"

    if not board.update(pos, symbol):
        print("Spot already taken!")
        continue

    if board.win():
        print("Game won!")
        board.display()
        break

    if board.draw():
        print("It's a draw!")
        board.display()
        break

    # Switch turns
    turn = 1 - turn
