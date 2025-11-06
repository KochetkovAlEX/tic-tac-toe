from gameparts import Board
from gameparts.exceptions import CellOccupeidError, FieldIndexException


def main():
    game = Board()
    current_player = "X"
    running = True
    game.display()
    while running:
        print(f"Ход делают {current_player}")
        while True:
            try:
                row = int(input("Введите номер строки: "))
                if row < 0 or row >= game.field_size:
                    raise FieldIndexException

                column = int(input("Введите номер столбца: "))
                if column < 0 or column >= game.field_size:
                    raise FieldIndexException

                if game.board[row][column] != " ":
                    raise CellOccupeidError
            except FieldIndexException:
                print(
                    f"Значение должно быть неотрицательным и меньше {game.field_size}."
                )
                print("Пожалуйста, введите значения для строки и столбца заново.")
                continue
            except CellOccupeidError:
                print("Ячейка занята")
                print("Выберите другие координаты.")
                continue

            except ValueError:
                print("Буквы вводить нельзя. Только числа.")
                print("Пожалуйста, введите значения для строки и столбца заново.")
                continue

            except Exception as e:
                print(f"Возникла ошибка {e}")
            else:
                break

        game.make_move(row, column, current_player)
        print("Ход сделан!")
        game.display()

        if game.check_win(current_player):
            print(f"Победил {current_player}")
            running = False
        elif game.is_board_full():
            print("Ничья")
            running = False

        current_player = "O" if current_player == "X" else "X"


if __name__ == "__main__":
    main()
