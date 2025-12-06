from board import Board

table = Board()

class PlayGame:
    def __init__(self):
        # 9 positions stored in a list
        self.grid = ["-","-","-","-","-","-","-","-","-"]

    def display(self):
        print(f"\n{self.grid[0]} {table.side()} {self.grid[1]} {table.side()} {self.grid[2]}")
        print(table.line())
        print(f"{self.grid[3]} {table.side()} {self.grid[4]} {table.side()} {self.grid[5]}")
        print(table.line())
        print(f"{self.grid[6]} {table.side()} {self.grid[7]} {table.side()} {self.grid[8]}\n")

    def update(self, pos, symbol):
        if self.grid[pos] in "XO":
            return False  # already used
        self.grid[pos] = symbol
        return True

    def win(self):
        wins = [
            (0, 1, 2),  # top row
            (3, 4, 5),  # middle row
            (6, 7, 8),  # bottom row
            (0, 3, 6),  # left column
            (1, 4, 7),  # middle column
            (2, 5, 8),  # right column
            (0, 4, 8),  # main diagonal
            (2, 4, 6)  # anti-diagonal
        ]

        for a, b, c in wins:
            if self.grid[a] in ("X", "O"):
                if self.grid[a] == self.grid[b] == self.grid[c]:
                    if self.grid[a] == "X":
                        print("Player X wins!")
                        return True
                    else:
                        print("Player O wins!")
                        return True

        return False

    def draw(self):
        if "-" not in self.grid:
            return True
        return False