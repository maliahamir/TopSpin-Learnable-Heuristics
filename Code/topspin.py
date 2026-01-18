class TopSpinState:

    def __init__(self, state, k=4):
        self.board = state
        self.size = len(state)
        self.flip_size = k

    def move_left(self):
        return TopSpinState(list(self.board[1:] + [self.board[0]]), self.flip_size)

    def move_right(self):
        return TopSpinState(list([self.board[-1]] + self.board[:-1]), self.flip_size)

    def flip(self):
        return TopSpinState(list(reversed(self.board[:self.flip_size])) + self.board[self.flip_size:], self.flip_size)

    def is_goal(self) -> bool:
        return self.board == list(range(1, self.size+1))

    def get_neighbors(self):
        neighbors = [self.flip(),
                self.move_left(),
                self.move_right()]
        return neighbors

    def get_state_as_list(self):
        return self.board

    def __str__(self):
        return str(self.board)

    def __hash__(self):
        return hash(tuple(self.board))

    def __eq__(self, other):
        return self.board == other.board and self.flip_size == other.flip_size
