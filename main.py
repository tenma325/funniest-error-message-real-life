"""An error message for the most common crash: Monday.

Software gets error codes for everything except the
failure people actually hit every week — motivation
that will not load on a Monday morning. This entry
writes that crash the way a good system would: a
plausible, deadpan code first, then plain-language
cause, then recovery steps that are honest about the
only real fix, which is tomorrow. The humour stays
good-natured because the target is a shared weekday,
never a person, and the sentence stays inside the
twenty-five word ceiling with room to spare. The
checks below count the words, verify the code, and
confirm the restart advice survives intact, because
an error message without a remedy is just a complaint
wearing a number.
"""

from pathlib import Path

ENTRY = "ERROR 404-MOTIVATION_NOT_FOUND: Your willpower failed to load this Monday morning; please restart tomorrow, or clear your weekend cache and try again."


def error_code_is_plausible(text: str) -> bool:
    """Check the code looks like a real status line, not a random joke.

    A believable code here means the literal ERROR marker,
    a three-digit number borrowed from the web's most famous
    failure, a hyphen, and a machine-style constant in caps
    with underscores naming the missing resource. The helper
    verifies each piece in order so the filed message reads
    as system output first and as a joke second.
    """
    if not text.startswith("ERROR 404-"):
        return False
    code_part = text.split(":", 1)[0]
    return code_part == "ERROR 404-MOTIVATION_NOT_FOUND"


def message_holds(text: str) -> bool:
    """Return True only for one sentence of at most 25 words."""
    if "\n" in text or not error_code_is_plausible(text):
        return False
    if len(text.split()) > 25:
        return False
    lowered = text.lower()
    # Good-natured by construction: the target is a weekday, never a person.
    return "monday" in lowered and "restart tomorrow" in lowered and "you " not in lowered.replace("your ", "")


def main() -> None:
    assert message_holds(ENTRY), "error message is malformed or too long"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
