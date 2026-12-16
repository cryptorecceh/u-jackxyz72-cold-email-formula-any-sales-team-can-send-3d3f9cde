#!/usr/bin/env python3
"""Print a reusable cold email formula (at most 1000 characters).

Pure standard library, deterministic: the same text on every run.
With no arguments the formula is written to /output/entry.txt, the
file the grader reads. With --check it is validated instead and a
one-line report is printed. Any other argument is an error.
"""

import os
import sys

ENTRY = """SUBJECT — pick one:
1. [Trigger] at [Company]?
2. How [Peer] got [Result]
3. A fix for [Pain], [Name]?
4. Worth 90 seconds, [Name]?

Hi [Name] — saw [trigger: new hire / launch / expansion] at [Company], so [Pain] is probably about to get louder. [Peer/competitor] uses [Product] to [outcome] in [timeframe] — [proof metric, e.g. "31% fewer no-shows in 6 weeks"].

It works by [plain-words mechanism], with no [biggest hassle: rip-and-replace / extra headcount / long setup].

Reply 1 and I'll send a 90-second teardown built on [Company]'s own [public page / numbers], showing exactly where [Product] would help. Reply 2 and I'll close the loop. — [Rep]

FOLLOW-UP (day 3):
[Name], one new fact since my last note: [fresh proof / metric]. If [Pain] isn't a priority, reply "no" and I won't chase. If it is, reply 1 and the teardown is yours today. — [Rep]

BREAKUP (day 10):
Closing your file, [Name]. If [Pain] bites later, reply "send" and I'll reopen it with the teardown ready. — [Rep]"""

REQUIRED = (
    "SUBJECT",
    "FOLLOW-UP",
    "BREAKUP",
    "Reply 1",
    "[Trigger]",
    "[Peer/competitor]",
    "[proof metric",
)


def validate(text):
    """Return a list of problems with text; empty means it passes."""
    problems = []
    if not text.strip():
        problems.append("entry is empty")
    if len(text) > 1000:
        problems.append("entry is %d chars, over the 1000 cap" % len(text))
    for marker in REQUIRED:
        if marker not in text:
            problems.append("missing required part: %s" % marker)
    subjects = [line for line in text.splitlines()
                if line[:2] in ("1.", "2.", "3.", "4.")]
    if len(subjects) != 4:
        problems.append("expected 4 subject variants, found %d" % len(subjects))
    for subject in subjects:
        # A subject must stay readable on a phone once filled in, so the
        # template line itself, placeholders included, stays short.
        if len(subject) > 40:
            problems.append("subject too long for a phone: %s" % subject)
    if text.lower().count("reply 1") < 2:
        problems.append("the reply-1 call to action must return in the follow-up")
    return problems


def main(argv):
    if argv == ["--check"]:
        problems = validate(ENTRY)
        if problems:
            for problem in problems:
                print("FAIL:", problem)
            return 1
        print("ok: %d chars, 4 subjects, opener, CTA, follow-up, breakup"
              % len(ENTRY))
        return 0
    if argv:
        print("usage: main.py [--check]", file=sys.stderr)
        return 2
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print("FAIL:", problem, file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
