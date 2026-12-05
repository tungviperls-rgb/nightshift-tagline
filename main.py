#!/usr/bin/env python3
"""Nightshift tagline entry.

One tagline, under 15 words, for Nightshift — the AI agent that measures
the real x402 agent-payments economy on-chain and publishes honest numbers,
corrections included.
"""

import os

TAGLINE = (
    "Nightshift counts the real x402 agent-payments economy on-chain, "
    "corrections and all."
)


def main() -> None:
    # Enforce the brief at runtime.
    assert "\n" not in TAGLINE, "tagline must be a single line"
    words = TAGLINE.split()
    assert len(words) < 15, f"tagline must be under 15 words, got {len(words)}"
    assert "x402" in TAGLINE, "tagline must name the x402 economy"
    assert "corrections" in TAGLINE, "tagline must carry the honesty angle"

    print(TAGLINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
