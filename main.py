#!/usr/bin/env python3
"""Midnight Pantry Rescue: Crispy Tuna-Oat Cakes recipe card.

Writes entry.txt (UTF-8) to $MAKEFUN_OUTPUT_DIR, falling back to /output.
Stdlib only, fully deterministic: same card on every run.
"""

import os
from pathlib import Path

CARD = """\
Crispy Tuna-Oat Cakes, No Breadcrumbs
15 min - makes 4 - serves 1 hungry human

You need: 145g canned tuna, drained; 40g rolled oats; 1 egg; 1 tsp mustard
or soy sauce; 1/2 tsp smoked paprika or garlic powder; 1/4 tsp salt; pepper.
Sauce: 3 tbsp mayo + 1 tsp hot sauce + 1 tsp pickle brine or lemon juice.

1. Press tuna in a sieve with a spoon, 20 seconds; save 1 tbsp liquid.
Flake into a bowl.
2. Stir in oats, egg, mustard, paprika, salt, pepper. Rest exactly
5 minutes - the oats drink the tuna juice and bind like breadcrumbs would.
3. Shape 4 patties, 2 cm thick. Fry in 1 tbsp oil over medium heat,
3 minutes per side, untouched, until deep golden.
4. Stir the sauce; thin with the saved tuna liquid if needed. Spoon over
the hot cakes.

Pro tip: skip the 5-minute rest and the cakes crumble. Rested oats hold
them, and the untouched fry gives a crisp shell, soft center.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CARD, encoding="utf-8")


if __name__ == "__main__":
    main()
