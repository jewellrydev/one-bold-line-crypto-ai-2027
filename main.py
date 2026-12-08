#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction (<=200 chars) to /output/entry.txt.
"""

ENTRY = (
    "In 2027, OpenAI will let agents hold USDC wallets; by December, "
    "agent wallets will hold $10B and settle more on-chain payments than "
    "humans — the first economy run by software."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
