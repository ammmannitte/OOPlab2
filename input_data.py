
from collections.abc import Callable

from const import EXIT_COMMANDS, MAX_QUERY_LENGTH
from error import InputError


class InputData:
    """Считывает и проверяет ввод. Ничего не выводит, кроме приглашения."""

    def __init__(self, input_func: Callable[[str], str] = input):
        self.__input = input_func

    def read_query(self) -> str | None:
        """Запрашивает поисковый запрос.

        Возвращает очищенный запрос или None, если введена команда выхода.
        Бросает InputError для пустого или слишком длинного запроса.
        """
        raw = self.__input(
            "\nВведите поисковый запрос (или 0 для завершения): ")
        query = self._normalize(raw)
        if query.lower() in EXIT_COMMANDS:
            return None
        if not query:
            raise InputError(
                "Запрос не может быть пустым или состоять только из пробелов.")
        if len(query) > MAX_QUERY_LENGTH:
            raise InputError(
                f"Запрос слишком длинный: максимум {MAX_QUERY_LENGTH} "
                f"символов, введено {len(query)}.")
        return query

    def read_choice(self, count: int) -> int | None:
        """Запрашивает номер статьи от 1 до count.

        Возвращает номер или None, если выбран новый поиск (0).
        Бросает InputError при некорректном вводе.
        """
        raw = self.__input(
            f"Номер статьи для открытия (1–{count}, 0 – новый поиск): "
        ).strip()
        if not raw:
            raise InputError("Введите номер статьи.")
        try:
            number = int(raw)
        except ValueError:
            raise InputError(
                f"«{raw[:30]}» – это не число. Введите номер статьи."
            ) from None
        if number == 0:
            return None
        if not 1 <= number <= count:
            raise InputError(
                f"Статьи с таким номером нет. Введите число от 1 до {count} "
                "или 0 для нового поиска.")
        return number

    @staticmethod
    def _normalize(raw: str) -> str:
        """Убирает управляющие символы и лишние пробелы."""
        printable = "".join(ch for ch in raw if ch.isprintable() or ch.isspace())
        return " ".join(printable.split())
