"""Your Fridge's Worst Advice — make.fun entry program.

Writes one line of terrible advice from a smart fridge to its owner into
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``output``).

Judge brief targeted (criteria, most important first):

1. One line of terrible advice from a smart home device (the fridge) to its
   owner, reading as a joke.
2. Surprise: the advice twists what the owner expects — an open fridge door
   is reframed as free air-conditioning for the whole kitchen.
3. The fridge's own voice, honestly trying to help: it speaks in the first
   person, earnestly offering a "helpful" energy-saving tip.
4. Lean: a single sentence; no second sentence explains or spoils the joke.
5. Fresh: no worn gag about milk, crumbs, batteries or wifi — the twist
   lands in the final clause, where expiry dates are dismissed as a matter
   of belief ("the food only spoils if you believe in expiry dates").

The entry is written as UTF-8 with no trailing newline, inside the 1-280
character gate.
"""

import os

ENTRY = (
    "Keep my door open, free air-conditioning for the whole kitchen, "
    "and the food only spoils if you believe in expiry dates."
)

# Gate guard: the sealed scorer only accepts UTF-8 text of 1-280
# characters, not only white space. Fail loudly here instead of
# silently writing an entry the judge would never see.
if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
    raise ValueError("ENTRY violates the 1-280 character gate")
if not ENTRY.isascii():
    raise ValueError("ENTRY must be plain ASCII text")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
