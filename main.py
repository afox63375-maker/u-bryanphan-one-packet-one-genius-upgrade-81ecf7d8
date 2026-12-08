"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.

The upgrade: charred spring-onion oil. Spring onions are charred black
at the edges, blitzed into sizzling garlic oil, and poured crackling
over the bowl — smoky, golden, loud, and the broth suddenly tastes
char-grilled. A home cook can do it tonight with two supermarket staples;
a chef recognises cong-you technique applied to a packet bowl.
"""

import os

SENTENCE = (
    "Char spring onions black at the edges, blitz them into sizzling "
    "garlic oil and pour it crackling over the noodles \u2014 smoky, "
    "golden and loud, the broth suddenly tastes char-grilled."
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
