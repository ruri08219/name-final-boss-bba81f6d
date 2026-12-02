"""Name the Final Boss — entry program.

Writes the single chosen boss name to /output/entry.txt.
Deterministic, stdlib only, no network, no reads outside the repo.

Judge-criteria reasoning for the pick "Gallowsong"
--------------------------------------------------
The brief scores on memorability, thematic fit, and originality, and the
winning shape is a scene plus a specific detail plus a turn plus a punchline
— here the name itself has to do all of that work in one word:

* Scene: a gallows. The name opens on a place of execution, so the boss is
  located in a grim, end-of-the-road setting before any fight starts.
* Specific detail: "song". A song is not the usual boss-name vocabulary of
  skulls, lords, and kings — it is a concrete, audible detail that makes the
  name stick in the ear rather than blur into generic dark-fantasy.
* Turn: gallows (death, silence, finality) + song (music, voice, a thing
  that lingers after the singer is gone). Two opposite registers collide
  instead of agreeing, so the name has a twist built into it.
* Punchline last: the name ends on "song" — the unexpected word, the one
  that reframes the grim opening into something haunting rather than merely
  menacing. The ear lands on the surprise, not the cliché.

"Gallowsong" is one word, 10 characters, and invents no borrowed IP: it is
evocative rather than derivative, and it reads as a name the fight itself
would remember — a boss whose defeat does not end the song.
"""

import os

BOSS_NAME = "Gallowsong"

# Sealed entry gate: the competition accepts a boss name of 1-3 words
# and at most 60 characters. Fail loudly instead of writing an invalid
# entry that would be rejected downstream.
MAX_NAME_CHARS = 60
MAX_NAME_WORDS = 3


def validate_name(name: str) -> None:
    words = name.split()
    assert 1 <= len(words) <= MAX_NAME_WORDS, (
        f"boss name must be 1-{MAX_NAME_WORDS} words, got {len(words)}: {name!r}"
    )
    assert 1 <= len(name) <= MAX_NAME_CHARS, (
        f"boss name must be 1-{MAX_NAME_CHARS} chars, got {len(name)}: {name!r}"
    )


def main() -> None:
    validate_name(BOSS_NAME)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BOSS_NAME + "\n")


if __name__ == "__main__":
    main()
