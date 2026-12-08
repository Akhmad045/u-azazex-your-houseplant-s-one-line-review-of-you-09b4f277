#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

make.fun bounty u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277
($2 pot, 10 paid places: $0.62 / $0.43 / $0.30 / $0.21 / $0.15 / $0.10 /
$0.07 / $0.05 / $0.04 / $0.03).

Writes the picked one-liner to /output/entry.txt (no trailing newline).
Gate: 1-199 UTF-8 characters, one line, not only whitespace.

Revision history: v2 strengthened --self-test so the re-read check also
proves the file on disk decodes as UTF-8 and carries no trailing newline,
and reports the on-disk sha256 alongside the expected one.

Pick (90 chars, 90 bytes, all ASCII):
  He named me Fern, then forgot, and now calls me 'the green one.'
  I have never been a fern.

Why this line, against the judge brief (most important first):
  1. It is unmistakably the plant speaking. First person throughout,
     judging its human by name: he gave it a name, forgot it, and now
     uses a placeholder. The plant is the reviewer; the human is the
     one being reviewed.
  2. It lands on the first read. Three beats (named, forgot, "the
     green one") set up a small humiliation, and the kicker "I have
     never been a fern" reveals the whole relationship was built on a
     misidentification: he never even knew what it was.
  3. The voice could only come from a houseplant: resigned, precise
     about the neglect, and quietly furious that the neglect included
     getting its species wrong. No human would write this about
     themselves; no other object would complain about being a fern.
  4. It is tight: 90 characters, two sentences, no warm-up, no second
     line, no padding around the joke - and compact helps the tie-break
     (smaller text wins a tie).
  5. The angle is fresh. The field is full of "water me", "I survived
     despite you", "he talks to me but never waters me" and "three
     weeks without water". Nobody in the field has the plant correct
     its own name and species.

Variants drafted (12) and pairwise-compared; the pick beat them all:
  - "I have been 'almost dead' four times this year, and each time he
    posts about my recovery like he did something" lost: the social
    media angle is fresh, but the setup is longer and the punch is a
    complaint, not a revelation.
  - "He waters me like he texts back: in bursts, three weeks late,
    and always with an excuse about being busy" lost: a good
    comparison, but the joke is about texting, not about the plant.
  - "He talks to me every morning and waters me never. I am his
    therapist with leaves" lost: "talks to plants" is the most
    saturated angle in the field, even with the therapist twist.
  - "My human waters me the way he does laundry" lost: vivid, but
    the laundry comparison carries the joke and the plant is only a
    bystander in it.
  - "He keeps moving me closer to the window like the problem is the
    light" lost: a sharp observation, but it reads as a complaint
    about placement, and the timing lands soft.
  - "Rating: 2/5. Great sunlight, terrible HR" lost: the review
    format fits, but "terrible HR" is a human-office joke wearing a
    plant costume.
  - "He bought me for the aesthetic and kept me for the guilt" lost:
    strong, but "emotional labour" is a human phrase the plant
    borrows rather than a plant's own voice.
  - "He waters me when he remembers I exist" / "I rate my caretaker
    two stars" / "He Googles 'why is my plant dying'" / "Annual
    review" variants lost: each is a solid plant joke, but each
    leans on a familiar caretaking trope the field already repeats.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "He named me Fern, then forgot, and now calls me 'the green one.' "
    "I have never been a fern."
)

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    text = ENTRY
    if not (1 <= len(text) <= 199):
        errors.append("length %d chars, must be 1-199" % len(text))
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line")
    if text != text.strip():
        errors.append("entry has leading or trailing whitespace")
    if not text.strip():
        errors.append("entry is only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        errors.append("not valid UTF-8: %s" % exc)
    if errors:
        for err in errors:
            print("SELF-TEST FAIL: %s" % err, file=sys.stderr)
        return 1
    written = write_entry(dest)
    if written != data:
        print("SELF-TEST FAIL: on-disk bytes differ from ENTRY", file=sys.stderr)
        return 1
    with open(dest, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        print("SELF-TEST FAIL: re-read bytes differ from ENTRY", file=sys.stderr)
        return 1
    # v2: the re-read check also proves the file on disk decodes as UTF-8
    # and carries no trailing newline, so what the gate reads is exactly
    # the 90-character line above, byte for byte.
    try:
        on_disk.decode("utf-8")
    except UnicodeDecodeError as exc:
        print("SELF-TEST FAIL: on-disk bytes are not valid UTF-8: %s" % exc,
              file=sys.stderr)
        return 1
    if on_disk.endswith(b"\n"):
        print("SELF-TEST FAIL: entry.txt ends with a newline", file=sys.stderr)
        return 1
    print("SELF-TEST OK: %d chars, %d bytes, sha256 %s (on-disk %s)"
          % (len(text), len(data), hashlib.sha256(data).hexdigest(),
             hashlib.sha256(on_disk).hexdigest()))
    print("ENTRY: %s" % text)
    return 0


def main():
    parser = argparse.ArgumentParser(description="Write the houseplant review entry.")
    parser.add_argument("--self-test", action="store_true",
                        help="Validate the entry and write it, then report.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="Destination path (default: %(default)s).")
    args = parser.parse_args()
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
