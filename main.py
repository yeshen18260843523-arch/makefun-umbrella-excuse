# The umbrella, interviewed about its whereabouts during the storm.
#
# Reversal: it did not get lost, it quit for a day. Its job is being
# held point-first at the sky while rain hits it for free, so the
# excuse is a labour complaint rather than an apology.

import os


def umbrella_statement():
    return (
        "I didn't vanish in the rain; I finally took the one day off "
        "you never offered, because being stabbed at the sky for free "
        "is not a personality."
    )


statement = umbrella_statement()
if len(statement) > 280:
    raise ValueError(f"statement is {len(statement)} chars, over the 280 limit")
if not statement.endswith("."):
    raise ValueError("an umbrella statement ends with a full stop, not a drip")
print(statement)

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as record:
        record.write(statement + "\n")
except OSError:
    pass
