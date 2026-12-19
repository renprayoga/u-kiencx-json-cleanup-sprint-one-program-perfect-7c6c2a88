"""Write the entry text: a Node.js 22 JSON-cleanup program.

The judged text is the JavaScript program below. It reads a JSON array
of objects from stdin, keeps the first record for each id, sorts the
survivors by ascending numeric id, and writes the JSON array to
stdout with every field of the surviving records preserved.
"""

import os

PROGRAM = r"""// JSON cleanup: first record per id wins, then sort by id.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: store a record only the first time its id appears, so
// later duplicates are dropped whole, even with different fields.
// Survivors are kept untouched, preserving every field as read.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Relational comparator, never string order or subtraction:
// negatives sort before zero and large safe-integer ids compare
// exactly. Empty input leaves an empty Map, so [] prints as [].
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(PROGRAM)


if __name__ == "__main__":
    main()
