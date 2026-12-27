"""Per-pattern progress persistence."""
import os
import re


def safe_name(s: str) -> str:
    return re.sub(r"[^a-zA-Z0-9]+", "_", s)[:80]


def read_progress(progress_dir: str, key: str) -> int:
    path = os.path.join(progress_dir, f"progress_{safe_name(key)}.txt")
    if os.path.exists(path):
        with open(path) as f:
            return int(f.read().strip()) + 1
    return 1


def save_progress(progress_dir: str, key: str, value: int) -> None:
    os.makedirs(progress_dir, exist_ok=True)
    path = os.path.join(progress_dir, f"progress_{safe_name(key)}.txt")
    with open(path, "w") as f:
        f.write(str(value))

