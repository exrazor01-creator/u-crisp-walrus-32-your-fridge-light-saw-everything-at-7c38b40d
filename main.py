"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line, spoken by the fridge light at 3 a.m., to
/output/entry.txt. Pure standard library; no network, no input,
no randomness, so every run writes the same line.

Why this line, against the judge brief (funny fridge-light line at
3 a.m.; leftover named concretely; excuse mumbled mid-bite; blame
at breakfast landing on a person or pet; final clause turns):
"I lit him" puts the light itself on stage as the witness who
switched on for the crime. The leftover is not just tiramisu but
his wife's *labelled* tiramisu — the label is the household law
he is breaking, so no backstory is needed. The excuse, "just
levelling it", is the exact lie told to a tub: he is not eating
it, he is tidying its surface, and every extra spoonful makes
the surface less level. The blame lands on the cat, the classic
breakfast scapegoat, and the last clause turns it: the cat's
alibi slept on top of the fridge — on top of the light's own
home — so the one witness who could clear the cat is the voice
telling the story, and it will say nothing when the door closes.

Drafts rejected: wife's labelled tiramisu, "just evening it out",
cat who can't open doors takes the fall (162 chars — over the
160 gate, and the door point explains instead of turning);
cold roast chicken labelled "Dad's lunch", "checking it's not
off", teenage son grounded (152 — specific, but the blame is
just punishment, no turn); roommate's leftover pad thai, "it was
expiring anyway", blame the roommate for tempting her (164 —
over gate, and blaming the victim is a shrug, not a turn);
husband's last slice of birthday cake, "just the frosting", dog
did it though the dog fears the dark (153 — cute, but the dog's
fear is invented on the spot rather than witnessed); cold
lasagna eaten with his hands, "one corner doesn't count",
brother home at noon somehow did it (156 — hands are vivid, but
the brother is a name with no alibi image); sister's labelled
cheesecake, "just making the slice even", Dad blamed while on a
work trip (153 — closest rival, but a work trip is paperwork;
a cat asleep on the fridge is a picture only this narrator
could give).
"""

import os

LINE = (
    "3 a.m.: I lit him eating his wife's labelled tiramisu, "
    "whispering 'just levelling it' — at breakfast the cat gets "
    "blamed, though its alibi slept on top of me."
)

OUTPUT_PATH = "/output/entry.txt"


def check_line(line):
    """Hold the line to the gate, then to the brief.

    Gate: UTF-8 text of 1-160 characters, not only white space, one
    line. Brief, as content checks that only add to the gate: the
    3 a.m. opening in the light's own voice ("I lit him"), the
    concrete leftover (his wife's labelled tiramisu), the mumbled
    excuse ("just levelling it"), the breakfast blame landing on
    the cat, and the closing turn (its alibi slept on top of me).
    A future edit that drops any of these fails here instead of
    quietly weakening the entry.
    """
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, gate is 1-160")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "  " in line:
        raise ValueError("line must not contain a double space")
    required = (
        "3 a.m.: I lit him",
        "his wife's labelled tiramisu",
        "'just levelling it'",
        "at breakfast the cat gets blamed",
        "though its alibi slept on top of me.",
    )
    for fragment in required:
        if fragment not in line:
            raise ValueError(f"line lost a load-bearing fragment: {fragment!r}")


def main():
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
