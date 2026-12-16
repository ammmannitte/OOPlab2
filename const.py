"""Константы программы поиска по Википедии."""

BASE_URL = "https://ru.wikipedia.org/w/api.php"

SEARCH_PARAMS = {
    "action": "query",
    "list": "search",
    "utf8": "",
    "format": "json",
    "srlimit": 10,
}

ARTICLE_URL = "https://ru.wikipedia.org/w/index.php?curid="

HEADERS = {
    "User-Agent": "WikiConsoleSearch/1.0 (educational project; Python urllib)",
}

TIMEOUT_SECONDS = 10
MAX_QUERY_LENGTH = 300
MAX_SNIPPET_LENGTH = 110
EXIT_COMMANDS = "0"