# The keys speak as a small household staff who have finally
# compared working conditions: the spare gets the warm drawer
# and no questions, the everyday set gets the cold pocket, the
# beach-trip sand, and all the blame at the door. Locking
# themselves in is framed as a roster dispute, not a malfunction,
# which keeps the excuse specific and in their own voice.

import os

# One sentence only, so the whole grievance has to ride on
# commas: drawer, keyring, and the unasked beach question.
line = (
    "We did not lock you out, we locked ourselves in, because "
    "the spare key gets the warm kitchen drawer and the good "
    "keyring while nobody has asked us where the beach-trip "
    "sand in our teeth came from."
)

assert len(line) <= 280
assert line.count(".") == 1
assert line.endswith(".")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(line + "\n")
print(line)

# Revision: read aloud once; "roster dispute" framing kept,
# a second sentence about the locksmith was cut so the entry
# stays exactly one sentence in the keys' own voice.
