from texttable import Texttable

class UI:
    def __init__(self, game):
        self.__game = game
        self.lastDir = 'w'

    def displayBoard(self):
        table = Texttable()
        for row in self.__game.board.board:
            table.add_row(row)
        print(table.draw())

    def getUserInput(self):
        direction = input("Enter direction(w/a/s/d): ")
        if self.lastDir == 'w' and direction == 's':
            print ("Invalid move! You can't change direction to opposite of current direction!")
            direction = input("Enter direction: w/a/s/d")

        elif self.lastDir == 's' and direction == 'w':
            print ("Invalid move! You can't change direction to opposite of current direction!")
            direction = input("Enter direction: w/a/s/d")

        elif self.lastDir == 'a' and direction == 'd':
            print ("Invalid move! You can't change direction to opposite of current direction!")
            direction = input("Enter direction: w/a/s/d")

        elif self.lastDir == 'd' and direction == 'a':
            print ("Invalid move! You can't change direction to opposite of current direction!")
            direction = input("Enter direction: w/a/s/d")

        if direction == 'w':
            self.__game.changeDir((-1,0))
            self.lastDir = 'w'
        elif direction == 'a':
            self.__game.changeDir((0,-1))
            self.lastDir = 'a'
        elif direction == 's':
            self.__game.changeDir((1,0))
            self.lastDir = 's'
        elif direction == 'd':
            self.__game.changeDir((0,1))
            self.lastDir = 'd'

    def run(self):
        while True:
            self.displayBoard()
            self.getUserInput()
            if not self.__game.moveSnake():
                print("GAME OVER! WONK WONK! :,(")
                break

