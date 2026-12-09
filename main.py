#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes one sentence describing the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.

Judge criteria (pairwise, model judge):
  1. One sentence, one upgrade, instant noodles -> restaurant-grade bowl.
  2. Deliciousness: the upgrade must sound mouth-watering, with a
     payoff a hungry eater would crave.
  3. Practicality: a real-world ingredient/step anyone can actually do.

Candidate upgrades considered (each judged on the three criteria):
  a. Egg-drop silky broth -- tasty, but the payoff reads thin.
  b. Peanut butter + sriracha creamy broth -- rich, but muddies the
     noodle flavour and feels like a second dish, not an upgrade.
  c. Sizzling garlic-chilli sesame oil -- vivid and practical, yet the
     payoff is mostly aroma, not a restaurant bowl.
  d. Butter + soy sauce + jammy six-minute egg -- WINNER: one compound
     finish, dead practical (butter, soy, one egg), and the payoff is a
     glossy, rich, restaurant-style bowl from a fifty-cent packet.
  e. Kimchi + melted cheese -- fun, but the funk splits the room and
     the cheese can turn the broth greasy.
  f. Toasted sesame + scallions -- fragrant, but too small a lift to
     call restaurant-grade.

Winner (d): butter and soy melt into the noodles for richness, the
jammy egg crowns it, and the closing contrast (cheap packet / rich
bowl) lands the restaurant-grade claim in one breath.
"""

import os
import sys


# The final entry: one sentence, 134 characters, one upgrade.
ENTRY = (
    "Melt a knob of butter and a splash of soy sauce into the noodles, "
    "then crown it with a jammy six-minute egg \u2014 cheap packet, "
    "rich bowl."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
# not whitespace only. 134 characters keeps us comfortably inside.
MAX_CHARS = 180


def output_path():
    """Resolve the output file, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(text):
    """Check the entry against the sealed gate before writing."""
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if text.strip().count(".") + text.count("\u2014") < 1:
        raise ValueError("entry does not read as one sentence")
    return text


def main():
    text = validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    return text


def run():
    """Print first, then write best-effort, always exit 0."""
    text = validate(ENTRY)
    print(text)
    try:
        path = output_path()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError as exc:
        # Printing already succeeded; a write failure must not
        # turn a valid entry into a crash.
        print("warning: could not write %s: %s" % (path, exc),
              file=sys.stderr)
    return 0


if __name__ == "__main__":
    # Deterministic: same entry on every run, no randomness,
    # no network, no clock. Two runs are byte-identical.
    sys.exit(run())
