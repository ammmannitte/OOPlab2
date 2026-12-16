"""Модель статьи Википедии."""

from dataclasses import dataclass

from const import ARTICLE_URL


@dataclass(frozen=True)
class Article:
    """Найденная статья: идентификатор страницы, заголовок и фрагмент текста."""

    pageid: int
    title: str
    snippet: str = ""

    @property
    def url(self) -> str:
        """Прямая ссылка на статью по идентификатору страницы."""
        return f"{ARTICLE_URL}{self.pageid}"