"""Открытие статьи в браузере."""

import webbrowser

from article import Article
from error import BrowserError


class Browser:
    """Открывает выбранную статью в браузере по умолчанию."""

    def open_article(self, article: Article) -> None:
        url = article.url
        try:
            opened = webbrowser.open(url)
        except webbrowser.Error as err:
            raise BrowserError(
                f"Не удалось открыть браузер. Откройте ссылку вручную: {url}"
            ) from err
        if not opened:
            raise BrowserError(
                f"Не удалось открыть браузер. Откройте ссылку вручную: {url}")
