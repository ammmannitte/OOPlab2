"""Вывод информации пользователю в консоль."""

from article import Article
from const import MAX_SNIPPET_LENGTH


class OutputData:
    """Форматированный вывод результатов, сообщений и ошибок."""

    @staticmethod
    def show_message(message: str) -> None:
        print(message)

    @staticmethod
    def show_error(message: str) -> None:
        print(f"Ошибка: {message}")

    def show_results(self, articles: list[Article]) -> None:
        """Выводит пронумерованный список найденных статей."""
        print(f"\nНайдено статей: {len(articles)}\n")
        for number, article in enumerate(articles, 1):
            print(f"{number}. {article.title} (ID: {article.pageid})")
            snippet = self._shorten(article.snippet)
            if snippet:
                print(f"   {snippet}")
        print()

    @staticmethod
    def _shorten(text: str) -> str:
        if len(text) <= MAX_SNIPPET_LENGTH:
            return text
        return text[:MAX_SNIPPET_LENGTH].rstrip() + "…"