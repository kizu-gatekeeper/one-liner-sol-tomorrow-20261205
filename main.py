"""SOL Tomorrow: The Sharpest Call Wins.

Writes a single bearish Solana call to /output/entry.txt. The call is
anchored to the tape at entry time: SOL near $61.70, down about 8.5% in
24 hours and about 14% on the week, sitting on its 24-hour low with no
bounce. The prediction, thesis and invalidation live in CALL below.
"""

import os
from pathlib import Path

# Tomorrow's target: continuation down to $58.50 unless $65.50 is reclaimed.
# Rationale: momentum, not hope — a low-pinned close after a steep weekly
# drop has historically resolved in the direction of the prevailing trend.
CALL = (
    "SOL closes tomorrow at $58.50, extending the slide from $61.70, "
    "because a -8.5% day pinning price at its 24h low after a -14% week "
    "shows capitulation with no bounce, not a bottom. This call dies if "
    "SOL reclaims and closes above $65.50."
)

# The sealed gate accepts UTF-8 text of 1 to 300 characters.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 300


def default_output_path() -> Path:
    """Resolve the output file, honouring MAKEFUN_OUTPUT_DIR if set."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def render_call() -> str:
    """Return the call as one normalised line, checked against the gate."""
    line = " ".join(CALL.split())
    assert "\n" not in line and "\r" not in line, "call must stay on one line"
    assert GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS, (
        f"call must be {GATE_MIN_CHARS}-{GATE_MAX_CHARS} characters, "
        f"got {len(line)}"
    )
    assert line.strip(), "call must not be only whitespace"
    return line


def write_call(path: Path | None = None) -> Path:
    """Write the call to *path* (or the default output path)."""
    target = path if path is not None else default_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render_call() + "\n", encoding="utf-8")
    return target


def main() -> None:
    written = write_call()
    print(f"Wrote {written} ({len(render_call())} chars): {render_call()}")


if __name__ == "__main__":
    main()
