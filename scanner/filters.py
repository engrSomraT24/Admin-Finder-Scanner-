"""Result filtering."""
from dataclasses import dataclass
from typing import Optional


@dataclass
class FilterConfig:
    show_200: bool = False
    show_errors: bool = True
    show_redirects: bool = True
    show_hits_only: bool = False
    show_all: bool = False


def should_show(status: int, has_number: bool, cfg: FilterConfig) -> bool:
    if cfg.show_all:
        return True
    if has_number:
        return True
    if cfg.show_hits_only:
        return False
    if 200 <= status < 300:
        return cfg.show_200
    if 300 <= status < 400:
        return cfg.show_redirects
    if status >= 400 or status == 0:
        return cfg.show_errors
    return False


def format_line(step: int, url: str, status: int,
                has_number: bool, cfg: FilterConfig) -> Optional[str]:
    if not should_show(status, has_number, cfg):
        return None
    tag = "✅ HIT" if has_number else f"[{status}]"
    return f"{step}: {url} -> {tag}"
