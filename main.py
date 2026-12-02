"""The Microwave's Best Excuse.

Writes the entry — one funny one-line excuse a microwave gives when it
stops heating food but keeps spinning — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Pure Python standard library only. Deterministic: the same bytes on every run.
The joke leans on the microwave's real behaviour — the plate keeps turning
while nothing heats — and gives it a deadpan excuse in the appliance's own
voice: the spin is a scenic tour, the heating element is on a personal day.
"""

import os
import sys

ENTRY = (
    "I'm not broken, I'm just giving your leftovers a slow scenic tour "
    "of my interior while the heating element takes a personal day."
)


def validate(text):
    """Enforce the competition gate: 1-280 chars, one line, one sentence."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) < 1 or len(text) > 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if text.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    if "!" in text or "?" in text or "#" in text:
        raise ValueError("entry must not contain !, ? or #")
    return text


def verify_output(path, expected):
    """Read the file back and prove the bytes on disk are exactly the entry."""
    with open(path, "rb") as handle:
        landed = handle.read()
    if landed != expected:
        raise ValueError("bytes on disk do not match the entry")
    validate(landed.decode("utf-8"))
    return landed


def main(argv):
    entry = validate(ENTRY)
    if "--check" in argv:
        print("check ok: %d characters, one line, one sentence, ends with a full stop" % len(entry))
        print(entry)
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = entry.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    landed = verify_output(path, data)
    print("wrote %d bytes to %s" % (len(landed), path))
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
