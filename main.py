"""Write the Midnight Pantry Rescue recipe card to entry.txt."""

import os
from pathlib import Path

ENTRY = """Crispy Tuna-Oat Cakes, No Breadcrumbs
15 minutes | Makes 4 cakes (serves 1-2)
Ingredients: 145g drained canned tuna; 40g rolled oats; 1 egg; 1 tsp mustard or soy sauce; 1/2 tsp smoked paprika or garlic powder; 1/4 tsp salt; 1/4 tsp black pepper. Sauce: 3 tbsp mayo, 1 tsp hot sauce, 1 tsp pickle brine or lemon juice.
1. Stir tuna, oats, egg, mustard or soy sauce, paprika or garlic powder, salt, and pepper until combined.
2. Rest exactly 5 minutes: the oats drink up the tuna juices and bind the cakes, so they hold together with no breadcrumbs.
3. Shape 4 patties. Fry in 2 tsp oil over medium heat, 3 minutes per side, untouched, until golden-crisp outside and tender inside.
4. Whisk the sauce and spoon it over the hot cakes.
Pro tip: Press the tuna in a sieve with a spoon's back for 20 seconds; save 1 tbsp of its liquid to loosen the sauce if thick.
"""


def output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    try:
        candidate = Path("/output")
        candidate.mkdir(parents=True, exist_ok=True)
        probe = candidate / ".write-test"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return candidate
    except OSError:
        return Path("./output")


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
