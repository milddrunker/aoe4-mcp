"""Bounded read of the local solo SCAR telemetry. Never return arbitrary log text."""

import re
import time
from pathlib import Path

_ROW = re.compile(rb"\[SGM4:1\] " + rb" ".join([rb"(\d{1,10})"] * 7) + rb" END(?:\s|$)")
_FIELDS = ("game_seconds", "food", "wood", "gold", "stone", "population", "population_cap")


def read_scar(path: Path) -> dict:
    if path.is_dir():
        candidates = [
            p
            for p in (path / "scarlog.txt", *path.glob("*/scarlog.txt"))
            if p.is_file() and not p.is_symlink()
        ]
        if not candidates:
            raise ValueError("No scarlog.txt in the specified Logfiles directory.")
        path = max(candidates, key=lambda f: f.stat().st_mtime_ns)
    if path.name.lower() != "scarlog.txt" or path.is_symlink() or not path.is_file():
        raise ValueError("Expected an existing, local scarlog.txt.")
    size = path.stat().st_size
    start = max(0, size - 512 * 1024)
    with path.open("rb") as stream:
        stream.seek(start)
        tail = stream.read(512 * 1024)
    matches = list(_ROW.finditer(tail.replace(b"\x00", b"")))
    if not matches:
        raise ValueError("No solo telemetry found. Check the SCAR script, game mode and log.")
    row = matches[-1]
    age = round(time.time() - path.stat().st_mtime, 1)
    state = dict(zip(_FIELDS, map(int, row.groups())))
    return {
        **state,
        "log_age_seconds": age,
        "source": "last_scar_sample",
        "stale_log": age > 12 or age < 0,
        "note": "Last logged values, not a live guarantee. Verify the game clock and resources in the image.",
    }
