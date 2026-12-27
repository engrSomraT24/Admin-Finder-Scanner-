"""Core scanning primitives."""
import re
import requests
from bs4 import BeautifulSoup


def page_has_number(response_text: str) -> bool:
    visible = BeautifulSoup(response_text, "html.parser").get_text(" ", strip=True)
    return bool(re.search(r"\d", visible))


def fetch(url: str, timeout: float = 10.0) -> requests.Response:
    return requests.get(url, timeout=timeout)
