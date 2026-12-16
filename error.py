"""Исключения программы поиска по Википедии."""


class WikipediaError(Exception):
    """Базовая ошибка программы (сообщение предназначено для пользователя)."""


class InputError(WikipediaError):
    """Некорректный ввод пользователя."""


class NetworkError(WikipediaError):
    """Ошибка сети или сервера при обращении к API."""


class ParseError(WikipediaError):
    """Не удалось разобрать ответ сервера."""


class BrowserError(WikipediaError):
    """Не удалось открыть статью в браузере."""