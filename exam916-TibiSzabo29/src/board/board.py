import random


class Board:
    def __init__(self, n, snake):
        self.__n = n
        self.__board = [[' ' for _ in range(n)] for _ in range(n)]
        self.__snake = snake
        self.placeSnake()
        self.placeApples()

    @property
    def board(self):
        return self.__board

    @property
    def n(self):
        return self.__n

    @property
    def snake(self):
        return self.__snake

    def placeSnake(self):
        for x, y in self.__snake:
            self.__board[x][y] = '+' if (x, y) != self.__snake[0] else '*'

    def placeApples(self):
        nrApples = 10
        for i in range(self.__n):
            for j in range(self.__n):
                if self.__board[i][j] == 'a':
                    self.__board[i][j] = ' '

        count = 0
        while count < nrApples:
            x = random.randint(0, self.__n - 1)
            y = random.randint(0, self.__n - 1)
            if self.__board[x][y] == ' ' and not self.isAdj(x, y):
                self.__board[x][y] = 'a'
                count += 1

    def isAdj(self, x, y):
        for dx, dy in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
            if 0 <= dx + x < self.__n and 0 <= y + dy < self.__n and self.__board[x + dx][y + dy] == 'a':
                return True
        return False

    def removeTail(self):
        if self.__snake:
            tail = self.__snake.pop()
            self.__board[tail[0]][tail[1]] = ' '