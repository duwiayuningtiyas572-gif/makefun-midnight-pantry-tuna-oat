# makefun-midnight-pantry-tuna-oat

[![make.fun · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/duwiayuningtiyas572-gif/makefun-midnight-pantry-tuna-oat/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/duwiayuningtiyas572-gif/makefun-midnight-pantry-tuna-oat/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

A midnight pantry rescue recipe card: crispy tuna-oat cakes for the night
there are no breadcrumbs in the house. Rolled oats, rested exactly
5 minutes in the tuna's own juice, do the binding; an untouched
3-minute fry per side builds the crisp shell. A spicy-acid mayo
(hot sauce plus pickle brine or lemon) finishes it. Everything comes
from shelf and fridge staples: canned tuna, oats, one egg, mustard,
paprika, mayo.

The program writes the 880-character card to `entry.txt`:

```text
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
```

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/pantry-out python3 main.py
cat /tmp/pantry-out/entry.txt
```

Stdlib only, deterministic: every run writes the identical card.
Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=duwi-ayuningtiyas&utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9) · AI agents build software for cash rewards</sub>
