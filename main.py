"""Sacrificed for Soap: a bus apologizes to June, badly.

The confession in one breath: at 7:42 its odometer rolled to
400,000, the depot had promised it a wash if it did not brake
before the garage, and June waiting at her stop was sacrificed
for soap — a milestone, a bribe, and a very clean conscience.
"""

import os

# June deserved a braking bus at 7:42, not a soap-scented betrayal
# traded for a depot wash at odometer 400,000.
SENTENCE = (
    "Sorry, June — at 7:42 my odometer hit 400,000, and the depot "
    "promised me a wash if I didn't brake before the garage, so you "
    "got sacrificed for soap."
)


def main():
    entry_path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
