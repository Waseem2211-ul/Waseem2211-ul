"""Check local CampusOS retrieval against its public, single-page compiler notes.

Run with the CampusOS dependencies installed. Pass the checkout path as the
only argument. No server, account, model or API key is needed.
"""

import argparse
import sys
from pathlib import Path

# A supporting phrase is taken verbatim from sample-notes.txt. None means
# the notes cannot answer the question and the system should return no source.
CASES = (
    ("What does a compiler translate?", "a source program into a target representation"),
    ("What does lexical analysis do?", "turns characters into a token stream"),
    ("What does a token identify?", "a category such as identifier"),
    ("What is a lexeme?", "particular sequence of characters"),
    ("What does parsing check?", "valid structure according to a grammar"),
    ("What does semantic analysis check?", "checks meaning"),
    ("What does a symbol table map?", "maps identifiers to properties"),
    ("What is intermediate code?", "between the front end and back end"),
    ("What is a semaphore?", None),
    ("Who invented the compiler?", None),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("campusos", type=Path, help="Path to a CampusOS checkout")
    root = parser.parse_args().campusos.resolve()
    if not (root / "server/study.py").is_file():
        parser.error("Expected server/study.py under the CampusOS checkout")
    sys.path.insert(0, str(root))
    from server.study import answer

    notes = (root / "sample-notes.txt").read_text(encoding="utf-8")
    first = found = abstained = supported = 0
    for question, phrase in CASES:
        result = answer([notes], question, mode="Ask", cloud=False)
        lines = result["text"].split("\n\n")
        if phrase is None:
            empty = not result["sources"]
            abstained += int(empty)
            outcome = "No source" if empty else "Irrelevant source"
        else:
            if phrase not in notes:
                raise ValueError(f"Expected phrase absent from the sample file: {phrase}")
            supported += 1
            rank = next(
                (i for i, line in enumerate(lines[:3], 1)
                 if phrase in line and line.endswith(" [1]")),
                None,
            )
            found += int(rank is not None)
            first += int(rank == 1)
            outcome = f"Match at {rank}" if rank else "Miss"
        print(f"{question:<41} {outcome}")

    print(f"\nSupporting sentence first: {first}/{supported}")
    print(f"Supporting sentence in top three: {found}/{supported}")
    print(f"No source for unanswered questions: {abstained}/{len(CASES) - supported}")


if __name__ == "__main__":
    main()
