#!/usr/bin/env python3
"""Write the entry program: a Node.js JSON cleanup utility.

The JavaScript below reads a JSON array of records from stdin, keeps the
first record seen for each id, sorts the survivors by numeric id in
ascending order, and writes the resulting JSON array to stdout.
"""

import os

ENTRY = r"""'use strict';
const fs = require('node:fs');

// Read the whole input at once: it is a single valid JSON array.
const records = JSON.parse(fs.readFileSync(0, 'utf8'));

// One pass, keeping the FIRST record for each id: later duplicates are
// ignored even when their other fields differ. A Map keys ids as numbers,
// so no string coercion or key-ordering surprises can creep in.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort by numeric id ascending. Compare directly instead of subtracting:
// with ids near the safe-integer limits a difference can exceed 2^53 and
// lose precision, while < and > stay exact for every safe integer,
// negatives included. An empty input simply yields an empty array here.
const sortedUnique = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Records are written back untouched, so every original field survives.
process.stdout.write(JSON.stringify(sortedUnique));
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
