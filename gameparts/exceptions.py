class FieldIndexException(IndexError):
    def __str__(self) -> str:
        return "Введено значение за границами игрового поля."


class CellOccupeidError(Exception):
    def __str__(self):
        return "Попытка изменить занятую ячейку"
