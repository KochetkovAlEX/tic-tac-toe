# Объявить класс.
class Board:
    """Класс, который описывает игровое поле."""

    field_size = 3

    def __init__(self) -> None:
        self.board = [
            [" " for _ in range(self.field_size)] for _ in range(self.field_size)
        ]

    # Метод, который обрабатывает ходы игроков.
    def make_move(self, row: int, col: int, player: str) -> None:
        self.board[row][col] = player

    # Метод, который отрисовывает игровое поле.
    def display(self) -> None:
        for row in self.board:
            print("|".join(row))
            print("-" * 5)

    def is_board_full(self) -> bool:
        for i in range(self.field_size):
            for j in range(self.field_size):
                if self.board[i][j] != " ":
                    return False
        return True

    # Этот метод будет определять победу.
    def check_win(self, player: str) -> bool:
        for i in range(3):
            if all([self.board[i][j] == player for j in range(3)]) or all(
                [self.board[j][i] == player for j in range(3)]
            ):
                return True
        # Тут реализована проверка по диагонали.
        if (
            self.board[0][0] == self.board[1][1] == self.board[2][2] == player
            or self.board[0][2] == self.board[1][1] == self.board[2][0] == player
        ):
            return True

        return False

    def save_result(self, data) -> None:
        with open("result.txt", "a", encoding="utf-8") as f:
            f.write(data + "\n")

    def __str__(self) -> str:
        return f"Объект игрового поля размером {self.field_size}x{self.field_size}"
