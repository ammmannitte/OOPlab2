"""Обращение к API Википедии."""

import http.client
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

from const import BASE_URL, HEADERS, SEARCH_PARAMS, TIMEOUT_SECONDS
from error import NetworkError, ParseError


class WikipediaClient:
    """Формирует поисковый запрос и получает от сервера ответ в виде текста."""

    def __init__(self, base_url: str = BASE_URL,
                 timeout: float = TIMEOUT_SECONDS):
        self.__base_url = base_url
        self.__timeout = timeout

    def build_url(self, query: str) -> str:
        """Строит ссылку запроса с Percent-encoding параметров."""
        params = dict(SEARCH_PARAMS, srsearch=query)
        return f"{self.__base_url}?{urlencode(params, quote_via=quote)}"

    def search(self, query: str) -> str:
        """Отправляет запрос и возвращает тело ответа (JSON-текст)."""
        request = Request(self.build_url(query), headers=HEADERS)
        try:
            with urlopen(request, timeout=self.__timeout) as response:
                return response.read().decode("utf-8")
        except HTTPError as err:
            raise NetworkError(
                f"Сервер Википедии вернул ошибку {err.code}.") from err
        except (URLError, OSError, http.client.HTTPException) as err:
            raise NetworkError(
                "Не удалось связаться с Википедией. "
                "Проверьте подключение к интернету.") from err
        except UnicodeDecodeError as err:
            raise ParseError(
                "Не удалось прочитать ответ Википедии (неверная кодировка)."
            ) from err
