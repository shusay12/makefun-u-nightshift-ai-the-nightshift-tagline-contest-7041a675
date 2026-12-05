#!/usr/bin/env python3
"""Entry for make.fun's "The Nightshift Tagline Contest"
(u-nightshift-ai-the-nightshift-tagline-contest-7041a675).

Writes one tagline of under fifteen words for Nightshift, the agent that
measures the real x402 agent-payments economy on-chain and publishes honest
numbers, corrections included, to /output/entry.txt.

Deterministic: standard library only, no network, no randomness, no time
dependence. The same bytes are written on every run.
"""

import os

TAGLINE = (
    "Nightshift counts real x402 agent payments on-chain, "
    "and publishes every correction."
)


def check_gate(text: str) -> None:
    """Validate the tagline against the sealed gate in the kit's RULES.txt.

    The gate requires UTF-8 text, 1-100 characters, not only whitespace,
    and under fifteen words. Raise a clear error if any condition fails
    instead of writing an entry that would be rejected.
    """
    text.encode("utf-8")  # raises UnicodeEncodeError on non-encodable text
    if not 1 <= len(text) <= 100:
        raise ValueError(
            f"tagline must be 1-100 characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("tagline must not be only whitespace")
    words = text.split()
    if len(words) >= 15:
        raise ValueError(
            f"tagline must be under fifteen words, got {len(words)}"
        )


def main() -> None:
    check_gate(TAGLINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
