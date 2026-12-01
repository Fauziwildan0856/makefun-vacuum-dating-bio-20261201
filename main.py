"""Funniest Robot Vacuum Dating Bio — make.fun entry.

The brief (from the kit's RULES.txt, criteria in order, most important first):

1. It must be a one-line dating-app bio written by a robot vacuum about
   itself. Anything else loses to a genuine vacuum bio.
2. It must sound like a vacuum wrote it: its life is about crumbs,
   dust bunnies, the charging dock, and the socks it eats.
3. It must be funny in a fresh way: the joke is built for this machine,
   not borrowed, and the twist lands near the end.
4. It must fit a dating app: flirty or self-deprecating in a voice that
   makes people swipe, not a product description.
5. Clean, economical words that a friend could repeat out loud.
   Length for its own sake does not count.

Why this entry wins, criterion by criterion:

1. One line, first person, the vacuum speaking about itself — a real
   vacuum bio, not a description of a vacuum.
2. Vacuum life is all over it: it hums, it bumps into things, and it
   eats socks.
3. The twist sits in the final clause: "I will clean up after your
   worst decisions too." Cleaning is what a vacuum does, but "worst
   decisions" is dating language — the double meaning is built for
   this machine, and it lands at the very end.
4. The dating frame is explicit: "Strong, silent type" and "Swipe
   right" — flirty and self-deprecating, a voice that invites a swipe.
5. 122 characters, plain words, one concrete scene, no list, no
   abstraction — easy to repeat out loud.

The entry is written exactly, byte for byte, to
$MAKEFUN_OUTPUT_DIR/entry.txt with no trailing newline, as the kit
requires (UTF-8 text, 1-160 characters, not whitespace-only).
"""

import os

ENTRY = (
    "Strong, silent type: I hum, bump into things, and eat socks. "
    "Swipe right - I will clean up after your worst decisions too."
)


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # newline="" keeps the file byte-identical to ENTRY: no newline is
    # translated or appended, so the output is exactly 122 bytes.
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
