#!/usr/bin/env python3
"""Let the umbrella explain, in one line, why it vanished in the rain.

The excuse works because the umbrella sounds less like lost property
and more like a neglected partner: the wind finally wanted it, while
its owner only ever calls once the soaking has already happened.
"""

import os
from pathlib import Path

# One line, at most 280 characters, spoken by the umbrella itself.
EXCUSE_CEILING = 280

# The apology, the romantic rival (a gust of wind), and the sting.
EXCUSE = (
    "Sorry I vanished mid-downpour — a gust of wind finally looked at "
    "me like more than a backup plan, and frankly, you only call when "
    "you're already wet."
)


def sanity_check_excuse(excuse: str) -> None:
    """Make sure the umbrella's story stays one line and in character."""
    if excuse.strip() == "":
        raise AssertionError("an empty excuse explains nothing")
    if excuse.count("\n") != 0:
        raise AssertionError("the excuse must be a single line")
    if len(excuse) > EXCUSE_CEILING:
        raise AssertionError(
            f"excuse is {len(excuse)} chars; ceiling is {EXCUSE_CEILING}"
        )
    # First person throughout: the umbrella is defending itself.
    assert excuse.startswith("Sorry I "), "open with the umbrella apologising"
    assert "backup plan" in excuse, "keep the neglected-partner framing"
    assert "gust of wind" in excuse, "the wind is the one who chose it"
    # The closing jab is the whole point, so it must land last.
    assert excuse.endswith("already wet."), "end on the owner's bad timing"
    assert "  " not in excuse, "no accidental double spaces"
    # Timing is the betrayal: it left mid-downpour, and says so frankly.
    assert "mid-downpour" in excuse and "frankly" in excuse, "keep the timing"


def publish_excuse() -> None:
    """Validate the excuse, write the entry file, and show the result."""
    sanity_check_excuse(EXCUSE)
    output_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_folder.mkdir(parents=True, exist_ok=True)
    entry_path = output_folder / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")
    print(f"{len(EXCUSE)}/{EXCUSE_CEILING} chars: {EXCUSE}")


if __name__ == "__main__":
    publish_excuse()
