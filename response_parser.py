"""Разбор JSON-ответа Википедии."""

import html
import json
import re

from article import Article
from error import ParseError

_TAG_RE = re.compile(r"<[^>]+>")


class ResponseParser:
    """Преобразует текст ответа сервера в список статей."""

    def parse(self, raw: str) -> list[Article]:
        """Возвращает список статей (возможно, пустой).

        Бросает ParseError, если ответ повреждён или содержит ошибку API.
        """
        try:
            data = json.loads(raw)
        except (json.JSONDecodeError, TypeError) as err:
            raise ParseError("Не удалось разобрать ответ Википедии.") from err
        if not isinstance(data, dict):
            raise ParseError("Ответ Википедии имеет неожиданный формат.")
        if "error" in data:
            raise ParseError(self._error_text(data["error"]))
        query = data.get("query")
        items = query.get("search") if isinstance(query, dict) else None
        if not isinstance(items, list):
            raise ParseError("В ответе Википедии нет списка результатов.")
        articles = (self._to_article(item) for item in items)
        return [article for article in articles if article is not None]

    @staticmethod
    def _error_text(error: object) -> str:
        info = error.get("info") if isinstance(error, dict) else None
        return f"Википедия вернула ошибку: {info or 'неизвестная ошибка'}."

    def _to_article(self, item: object) -> Article | None:
        """Создаёт статью из элемента ответа; повреждённые элементы пропускает."""
        if not isinstance(item, dict):
            return None
        pageid, title = item.get("pageid"), item.get("title")
        if (not isinstance(pageid, int) or isinstance(pageid, bool)
                or not isinstance(title, str) or not title.strip()):
            return None
        return Article(pageid, title.strip(), self._clean(item.get("snippet")))

    @staticmethod
    def _clean(snippet: object) -> str:
        """Убирает HTML-теги подсветки и лишние пробелы из фрагмента."""
        if not isinstance(snippet, str):
            return ""
        text = html.unescape(_TAG_RE.sub("", snippet))
        return " ".join(text.split())
