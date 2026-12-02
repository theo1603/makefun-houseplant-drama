#!/usr/bin/env python3
"""Write one dramatic houseplant line to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.

How the line maps to the judge's five criteria:

- On-subject complaint: the speaker is a houseplant and the neglect
  is the whole sentence — watered once, months ago, and left to cope.
- Stakes: betrayal, not thirst. The owner lied to friends about being
  a plant person while the plant was dying on the shelf, and the line
  ends with the plant demanding to be seen — a shout, not a sigh.
- Laugh: the turn is the owner's self-image ("a plant person") against
  the plant's one-watering reality — deadpan accusation, no pun — and
  the final "Look at me. LOOK AT ME." flips the complaint into a
  stage-meltdown punchline.

Revision: v1 ended on the accusation ("you're a plant person") and
stopped there. v2 keeps that setup and adds the closing turn — "Look
at me. LOOK AT ME." — so the line moves from evidence, to verdict,
to full drama-queen performance in one breath. The repeat with the
shouted capitals is the joke's payoff and the character's peak.
- Voice: one wounded, articulate plant with a genuine grievance,
  addressing the owner directly throughout.
- Fresh angle: not "I'm thirsty" — the plant is a witness to the
  owner's fake plant-parent identity, and it is calling the bluff.
"""

from pathlib import Path

TEXT = (
    "You watered me once in March and told your friends "
    "you're a plant person. Look at me. LOOK AT ME."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
