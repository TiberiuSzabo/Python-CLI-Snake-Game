from src.board.board import Board
from src.game.game import Game
from src.ui.ui import UI

def main():
    n = 7
    snake = [(n//2, n//2), (n//2, n//2-1), (n//2, n//2-2)]
    board = Board(n, snake)
    game = Game(board) # Game va lua șarpele din board
    ui = UI(game)

    ui.run()

if __name__ == "__main__":
    main()