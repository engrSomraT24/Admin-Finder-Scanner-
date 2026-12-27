"""Auto-browse loop: build URL, load pane, record result."""
import time
from dataclasses import dataclass
from typing import Callable, Optional

from .browser import BrowserPane
from .core import page_has_number
from .progress import read_progress, save_progress


@dataclass
class BrowseResult:
    step: int
    url: str
    status: int
    has_number: bool
    body: str = ""


def autobrowse_simple(base_url: str, pane: BrowserPane, progress_dir: str,
                      max_n: int = 100, delay: float = 1.0,
                      store=None, on_result: Optional[Callable] = None,
                      logger=print) -> bool:
    start = read_progress(progress_dir, base_url)
    logger(f"=== auto-browse simple (from {start}) ===")

    for i in range(start, max_n + 1):
        if store and store.stop_requested:
            logger("stopped by user")
            return False
        url = base_url.format(i)
        status, body = pane.load(url)
        has_num = page_has_number(body) if status == 200 and body else False
        r = BrowseResult(step=i, url=url, status=status,
                         has_number=has_num, body=body)
        if on_result:
            on_result(r)
        if has_num:
            logger(f"✅ number found at step {i}")
            return True
        save_progress(progress_dir, base_url, i)
        time.sleep(delay)
    return False


def autobrowse_cumulative(prefix_url: str, pane: BrowserPane, progress_dir: str,
                          max_n: int = 100, delay: float = 1.0,
                          store=None, on_result: Optional[Callable] = None,
                          logger=print) -> bool:
    start = read_progress(progress_dir, "cum_" + prefix_url)
    logger(f"=== auto-browse cumulative (from {start}) ===")

    for i in range(start, max_n + 1):
        if store and store.stop_requested:
            logger("stopped by user")
            return False
        numbers = ",".join(str(n) for n in range(1, i + 1))
        url = prefix_url + numbers
        status, body = pane.load(url)
        has_num = page_has_number(body) if status == 200 and body else False
        r = BrowseResult(step=i, url=url, status=status,
                         has_number=has_num, body=body)
        if on_result:
            on_result(r)
        if has_num:
            logger(f"✅ number found at step {i}")
            return True
        save_progress(progress_dir, "cum_" + prefix_url, i)
        time.sleep(delay)
    return False

