class Game:
    def __init__(self, board):
        self.__board = board
        self.__snake = board.snake
        self.direction = (0, 1)

    @property
    def board(self):
        return self.__board

    def moveSnake(self):
        headX, headY = self.__snake[0]
        newHead = (headX + self.direction[0], headY + self.direction[1])

        if not self.validMove(newHead):
            return False

        ate_apple = self.__board.board[newHead[0]][newHead[1]] == 'a'

        self.__snake.insert(0, newHead)

        if not ate_apple:
            self.__board.removeTail()
        else:
            self.__board.placeApples()

        self.__board.board[newHead[0]][newHead[1]] = '*'
        if len(self.__snake) > 1:
            old_head = self.__snake[1]
            self.__board.board[old_head[0]][old_head[1]] = '+'

        return True

    def validMove(self, position):
        x, y = position
        if not (0 <= x < self.__board.n and 0 <= y < self.__board.n):
            return False
        if self.__board.board[x][y] in ['*', '+']:
            return False
        return True

    def changeDir(self, direction):
        if (self.direction[0] + direction[0], self.direction[1] + direction[1]) != (0, 0):
            self.direction = direction