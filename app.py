"""Основной сценарий программы: связывает все компоненты."""

from article import Article
from browser import Browser
from error import BrowserError, InputError, WikipediaError
from input_data import InputData
from output_data import OutputData
from response_parser import ResponseParser
from wikipedia_client import WikipediaClient


class WikipediaApp:
    """Цикл «запрос → поиск → список → выбор → браузер»."""

    def __init__(self, input_data: InputData, client: WikipediaClient,
                 parser: ResponseParser, output: OutputData, browser: Browser):
        self.__input = input_data
        self.__client = client
        self.__parser = parser
        self.__output = output
        self.__browser = browser

    def run(self) -> None:
        self.__output.show_message("=== Поиск по Википедии ===")
        try:
            while True:
                try:
                    query = self.__input.read_query()
                except InputError as err:
                    self.__output.show_error(str(err))
                    continue
                if query is None:
                    break
                self._search(query)
        except (EOFError, KeyboardInterrupt):
            print()
        self.__output.show_message("Работа завершена.")

    def _search(self, query: str) -> None:
        """Этапы 2–4: запрос к серверу, разбор ответа, вывод результатов."""
        self.__output.show_message("Ищем статьи…")
        try:
            raw = self.__client.search(query)
            articles = self.__parser.parse(raw)
        except WikipediaError as err:
            self.__output.show_error(str(err))
            return
        if not articles:
            self.__output.show_message(
                f"По запросу «{query}» ничего не найдено. "
                "Попробуйте изменить запрос.")
            return
        self.__output.show_results(articles)
        self._choose_and_open(articles)

    def _choose_and_open(self, articles: list[Article]) -> None:
        """Этап 5: выбор статьи и открытие в браузере."""
        while True:
            try:
                number = self.__input.read_choice(len(articles))
            except InputError as err:
                self.__output.show_error(str(err))
                continue
            if number is None:
                return
            article = articles[number - 1]
            try:
                self.__browser.open_article(article)
            except BrowserError as err:
                self.__output.show_error(str(err))
            else:
                self.__output.show_message(f"Открыта статья: {article.title}")
            return
