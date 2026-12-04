"""Bitcoin Price Call: One Number, One Case.

Writes a single 211-character BTC/USD forecast for 21:00 WIB
(14:00 UTC), 5 December 2026 to /output/entry.txt.

The forecast is a fixed text decided at build time from live market
data (CoinGecko BTC/USD, read 2026-12-04 10:09 WIB): spot $52,405,
down 11.6% over 24h and flat (-0.2%) over 6h. No setup for a breakout
or a fenced mean reversion applied, so the mild-continuation step
was used: spot minus 2% (the quarter of yesterday's $8,177 range,
$2,044, capped at 2% of spot, $1,048) gives $51,357, rounded to the
nearest $100 -> $51,400, 1.9% below spot.

Stdlib only, no network, deterministic: the same bytes every run.
"""

import hashlib
import os

ENTRY = (
    "BTC/USD: $51,400 at 21:00 WIB (14:00 UTC), 5 Dec 2026. "
    "Down 11.6% in 24h and flat over 6h, so the drift continues: "
    "$52,405 minus 2% gives the target. "
    "Invalidated by an hourly close below yesterday's $51,289 low."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard: refuse to write an invalid entry instead of silently
    # emitting one that the grader would reject (empty or >280 chars).
    if not ENTRY.strip():
        raise ValueError("ENTRY is empty")
    if len(ENTRY) > 280:
        raise ValueError(f"ENTRY is {len(ENTRY)} chars, exceeds 280-char limit")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = ENTRY.encode("utf-8")
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        # Guarantee mode 644 regardless of the shell umask (0007 here
        # would otherwise leave 0640).
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)

    # Self-check: read the file back from disk and verify it holds
    # exactly the bytes we intended to write.
    expected = hashlib.sha256(data).hexdigest()
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("entry.txt bytes differ from ENTRY")
    if hashlib.sha256(written).hexdigest() != expected:
        raise SystemExit("entry.txt sha256 mismatch")


if __name__ == "__main__":
    main()
