"""Display fetcher for the URL pane. Safe on desktop and Android."""
import urllib.request
import urllib.error
from typing import Tuple


class BrowserPane:
    """Fetches the generated URL and returns status + text preview."""

    def __init__(self, parent_widget=None):
        self.parent = parent_widget
        self.last_url = ""
        self.last_status = 0
        self.last_body = ""

    def load(self, url: str, timeout: float = 10.0) -> Tuple[int, str]:
        self.last_url = url
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": "X2.0-HacKbar-Finder/1.0"}
            )
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = resp.read().decode("utf-8", errors="replace")
                status = resp.status
            self.last_status = status
            self.last_body = body[:20000]
            return status, self.last_body
        except urllib.error.HTTPError as exc:
            self.last_status = exc.code
            self.last_body = ""
            return exc.code, ""
        except (urllib.error.URLError, TimeoutError, OSError):
            self.last_status = 0
            self.last_body = ""
            return 0, ""
