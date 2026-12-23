#!/usr/bin/env python3
"""Emit the AI-stocks-or-Bitcoin call for the make.fun harness."""

from pathlib import Path

LINE = (
    "AI stocks beat Bitcoin over the next 12 months: earnings compound as "
    "intelligence is rented by the hour, while scarcity still needs a "
    "fresh bidder."
)
LIMIT = 180


def validate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("line must not be blank")
    if len(cleaned) > LIMIT:
        raise ValueError(f"{len(cleaned)} characters exceeds the {LIMIT} limit")
    if "\n" in cleaned or "  " in cleaned:
        raise ValueError("line must be one clean line")
    for required in ("AI stocks", "Bitcoin", "12 months"):
        if required not in cleaned:
            raise ValueError(f"missing required call detail: {required}")
    return cleaned


def destination() -> Path:
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    text = validate(LINE)
    target = destination()
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} of {LIMIT} characters -> {target})")


if __name__ == "__main__":
    main()
