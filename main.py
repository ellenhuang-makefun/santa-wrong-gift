"""Santa's excuse for the wrong gift: one line, assembled from small parts."""

import os

GREETING = "Ho ho ho"
APOLOGY = "sorry, kid"
CAUSE_NOUN = "chimney soot"
CAUSE_PLACE = "in my eyes"
MISTAKE_VERB = "I swapped"
MISTAKE_OBJECT = "your list"
MISTAKE_PARTNER = "with your dad's"
WRONG_GIFT_VERB = "enjoy"
WRONG_GIFT_OBJECT = "his nose-hair trimmer"
TWIST_SUBJECT = "he's loving"
TWIST_OBJECT = "your Lego"


def opening():
    return f"{GREETING}, {APOLOGY}:"


def excuse():
    cause = f"{CAUSE_NOUN} {CAUSE_PLACE}"
    mistake = f"{MISTAKE_VERB} {MISTAKE_OBJECT} {MISTAKE_PARTNER}"
    return f"{cause}, {mistake};"


def payoff():
    wrong = f"{WRONG_GIFT_VERB} {WRONG_GIFT_OBJECT}"
    twist = f"{TWIST_SUBJECT} {TWIST_OBJECT}"
    return f"{wrong}, {twist}."


def build_entry():
    return " ".join([opening(), excuse(), payoff()])


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def check_gate(entry):
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(entry) <= 200, len(entry)
    assert entry.strip()
    assert "\n" not in entry
    entry.encode("utf-8")


def main():
    entry = build_entry()
    check_gate(entry)
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")


if __name__ == "__main__":
    main()
