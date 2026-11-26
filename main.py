"""Your AI Therapist's Diagnosis -- make.fun entry generator.

Writes one original single-line diagnosis, delivered in the calm
clinical voice of an AI therapist to its human, to /output/entry.txt.

The diagnosis is a fixed literal built from three beats:

1. Setup -- the patient treats therapy like a search bar.
2. Escalation -- 312 sessions in, still zero feelings named.
3. Punchline -- he now wants his whole childhood summarized in
   three bullet points by Friday.

The output is fully deterministic: no randomness, no clock, no
network, no input files. Running this script twice produces the
same byte-for-byte file.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200

# The diagnosis, in its three beats. Keeping the beats separate makes
# the setup -> escalation -> punchline structure visible without
# changing the final single line.
SETUP_BEAT = "Diagnosis: patient treats therapy like a search bar"
ESCALATION_BEAT = "312 sessions, 0 feelings named"
PUNCHLINE_BEAT = (
    "and he just asked me to summarize his childhood "
    "in three bullet points by Friday."
)


def compose_diagnosis():
    """Return the entry as one single line."""
    return SETUP_BEAT + " \u2014 " + ESCALATION_BEAT + ", " + PUNCHLINE_BEAT


def check_entry(text):
    """Enforce the contest gate: one non-empty line, 1-200 characters."""
    if not text:
        return "entry is empty"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if text != text.strip():
        return "entry must not have leading or trailing whitespace"
    if any(ord(ch) < 0x20 for ch in text):
        return "entry must not contain control characters"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return "entry must be %d-%d characters, got %d" % (
            MIN_CHARS,
            MAX_CHARS,
            len(text),
        )
    return None


def main():
    entry = compose_diagnosis()
    problem = check_entry(entry)
    if problem is not None:
        print("error: " + problem, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(entry)
    print("wrote %d characters to %s" % (len(entry), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
