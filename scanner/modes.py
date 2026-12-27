"""Simple and cumulative probing modes."""
import time
from .core import fetch, page_has_number
from .progress import read_progress, save_progress


def run_simple_pattern(base_url: str, progress_dir: str,
                       max_n: int = 100, delay: float = 1.0,
                       logger=print, store=None,
                       on_hit=None, on_progress=None) -> bool:
    start = read_progress(progress_dir, base_url)
    logger(f"=== {base_url} (simple mode) ===")
    logger(f"Starting from {start}...")

    for i in range(start, max_n + 1):
        if store and store.stop_requested:
            logger("Stopped by user.")
            return False
        url = base_url.format(i)
        try:
            resp = fetch(url)
            logger(f"{i}: {url} -> {resp.status_code}")
            if on_progress:
                on_progress(i, max_n)
            if resp.status_code != 200:
                continue
            if page_has_number(resp.text):
                if on_hit:
                    on_hit("simple", i, url, resp.status_code)
                return True
            save_progress(progress_dir, base_url, i)
        except Exception as e:
            logger(f"{i}: error: {e}")
        time.sleep(delay)

    logger(f"No number found up to {max_n}.")
    return False


def run_cumulative_pattern(prefix_url: str, progress_dir: str,
                           max_n: int = 100, delay: float = 1.0,
                           logger=print, store=None,
                           on_hit=None, on_progress=None) -> bool:
    start = read_progress(progress_dir, "cum_" + prefix_url)
    logger(f"=== {prefix_url} (cumulative mode) ===")
    logger(f"Starting from {start}...")

    for i in range(start, max_n + 1):
        if store and store.stop_requested:
            logger("Stopped by user.")
            return False
        numbers = ",".join(str(n) for n in range(1, i + 1))
        url = prefix_url + numbers
        try:
            resp = fetch(url)
            logger(f"{i}: {url} -> {resp.status_code}")
            if on_progress:
                on_progress(i, max_n)
            if resp.status_code != 200:
                continue
            if page_has_number(resp.text):
                if on_hit:
                    on_hit("cumulative", i, url, resp.status_code)
                return True
            save_progress(progress_dir, "cum_" + prefix_url, i)
        except Exception as e:
            logger(f"{i}: error: {e}")
        time.sleep(delay)

    logger(f"No number found up to {max_n}.")
    return False
