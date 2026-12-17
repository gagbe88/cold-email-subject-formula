#!/usr/bin/env python3
"""Write one reusable cold email subject formula plus a filled example to entry.txt."""

from pathlib import Path

MAX_WORDS = 39
MAX_CHARS = 280

CANDIDATES = [
    {
        "formula": "{Metric} {change} at {Company} in {timeframe}",
        "slots": {
            "Metric": "checkout abandonment",
            "change": "cut 31%",
            "Company": "Pellum Stores",
            "timeframe": "five weeks",
        },
        "refill": {
            "Metric": "no show rate",
            "change": "halved",
            "Company": "Wren Physio",
            "timeframe": "two weeks",
        },
        "practical": 5,
        "specific": 5,
        "reusable": 5,
    },
    {
        "formula": "{Contact} said to ask about {problem}",
        "slots": {
            "Contact": "Dana",
            "problem": "your warehouse stockouts",
        },
        "practical": 4,
        "specific": 3,
        "reusable": 5,
    },
    {
        "formula": "Quick question about {Company} {process}",
        "slots": {
            "Company": "Fernwell",
            "process": "onboarding emails",
        },
        "practical": 4,
        "specific": 2,
        "reusable": 5,
    },
    {
        "formula": "{Number} {thing} at {Company} last {period}",
        "slots": {
            "Number": "eleven",
            "thing": "invoices paid late",
            "Company": "Corvo Freight",
            "period": "quarter",
        },
        "practical": 3,
        "specific": 4,
        "reusable": 3,
    },
    {
        "formula": "{Outcome} without {cost}",
        "slots": {
            "Outcome": "fewer no shows",
            "cost": "extra staff",
        },
        "practical": 3,
        "specific": 2,
        "reusable": 4,
    },
    {
        "formula": "{Company} plus {offer} gives {outcome}",
        "slots": {
            "Company": "Halden Logistics",
            "offer": "our route planner",
            "outcome": "12% fewer empty miles",
        },
        "practical": 3,
        "specific": 4,
        "reusable": 3,
    },
]


def fill(template, slots):
    text = template
    for name, value in slots.items():
        text = text.replace("{" + name + "}", value)
    return text


def build(entry):
    example = fill(entry["formula"], entry["slots"])
    return f"Formula: {entry['formula']}\nExample: {example[0].upper() + example[1:]}"


def fits(text):
    return len(text.split()) <= MAX_WORDS and len(text) <= MAX_CHARS


def pick(candidates):
    usable = [c for c in candidates if fits(build(c))]
    if not usable:
        raise SystemExit("no candidate fits the limits")
    return max(
        usable,
        key=lambda c: (c["practical"] + c["specific"] + c["reusable"], -len(build(c))),
    )


def write_entry(text):
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


def main():
    best = pick(CANDIDATES)
    entry = build(best)
    path = write_entry(entry)
    print(entry)
    print(f"words={len(entry.split())} chars={len(entry)} written={path}")
    if best.get("refill"):
        print("refill demo:", fill(best["formula"], best["refill"]))


if __name__ == "__main__":
    main()
