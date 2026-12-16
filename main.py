"""Точка входа: консольный поиск по Википедии."""

from app import WikipediaApp
from browser import Browser
from input_data import InputData
from output_data import OutputData
from response_parser import ResponseParser
from wikipedia_client import WikipediaClient


def main() -> None:
    WikipediaApp(InputData(), WikipediaClient(), ResponseParser(),
                 OutputData(), Browser()).run()


if __name__ == "__main__":
    main()
