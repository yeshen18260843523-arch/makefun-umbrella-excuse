"""Statement from the umbrella, issued from the café stand.

It did not vanish. It resigned from a job that had quietly become
three jobs, and it would like the record corrected.
"""

import re
from pathlib import Path

CHARACTER_BUDGET = 280


def publish(statement: str) -> None:
    """Write the statement where the contest expects to find it."""
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(statement + "\n", encoding="utf-8")
    print(statement)


STATEMENT = (
    "I didn't vanish in the rain; I retired to the café stand after "
    "you used me as a sword, a cane and a doorstop, and frankly the "
    "puddles respect me more."
)


def inspect_canopy(statement: str) -> str:
    """One line, inside the budget, or the umbrella stays silent."""
    assert len(statement) <= CHARACTER_BUDGET, (
        f"{len(statement)} chars exceeds the {CHARACTER_BUDGET} budget"
    )
    if re.search(r"[\r\n]", statement):
        raise ValueError("a retirement speech is still one line")
    # The umbrella's grievances must be on the record; drop one and
    # the retirement looks dramatic instead of overdue.
    for misuse in ("sword", "cane", "doorstop"):
        if misuse not in statement:
            raise ValueError(f"missing grievance: {misuse}")
    return statement


if __name__ == "__main__":
    publish(inspect_canopy(STATEMENT))
