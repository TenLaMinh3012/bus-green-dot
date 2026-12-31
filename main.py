"""Build one sentence in the voice of a bus that skipped its stop."""

from pathlib import Path

# First draft blamed the timetable in general, which any train could say.
# The depot's little green dot is the bus-specific pressure: it is the
# report card the bus is protecting when it chooses not to stop.
CONFESSION = "I saw you waving, I was three minutes late"
EXCUSE = (
    "so I chose the timetable over you, because my depot manager "
    "checks that little green dot like it's my report card"
)


def build_entry() -> str:
    """Join the confession and the excuse into a single sentence."""
    return f"{CONFESSION}, {EXCUSE}."


def main() -> None:
    entry = build_entry()
    assert entry, "entry must not be empty"
    assert len(entry) <= 280, f"entry is {len(entry)} chars, limit is 280"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.endswith("."), "entry must end as a sentence"

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
