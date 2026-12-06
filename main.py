"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes a single-sentence roast of overhyped AI agents to /output/entry.txt.
The line aims at the hype itself: agents sold as tireless, team-replacing
workers that still need a human standing over them, watching every move.
"""

import os

ROAST = (
    "Your AI agent works 24/7, replaces your whole team, "
    "and still needs you to watch it like a toddler with a marker."
)


def main() -> None:
    text = ROAST.strip()
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    # One sentence: exactly one sentence-ending full stop, at the end.
    assert text.endswith(".") and text.count(".") == 1, "entry must be a single sentence"
    assert not any(name in text for name in ("OpenAI", "Google", "Microsoft")), "no named company"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
