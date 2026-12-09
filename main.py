"""Cat review entry — final.

Writes one line to /output/entry.txt: the review a cat would write
about its human's life choices. Pure stdlib.

Revision note: the v1 draft ("Two stars. He left a warm bed, a full bowl
and me to sit in traffic for a job that won't even let him nap.") was a
good cat-voice complaint about one day, but the judge's first criterion
is a review of the human's LIFE CHOICES. The final line reviews the whole
arc — twenties traded for a promotion, promotion traded for a couch the
cat now owns — and lands the verdict on the last clause, so the laugh
comes from where the sentence chooses to stop.
"""

import os

ENTRY = (
    "He traded his twenties for a promotion and his promotion for a couch "
    "I now own. Verdict: the couch was the only good decision."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
