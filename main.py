#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

A deterministic, standard-library-only program. Running it prints one
complete upgraded fried rice recipe: measured sauce, protein, vegetables,
eggs and aromatics, numbered steps with time and heat level, two
variations, and three tips for keeping the rice separate and smoky.
"""

import os
import sys

HEADER = """\
THE SERIOUSLY UPGRADED FRIED RICE RECIPE
=========================================
Serves 2  |  Prep 10 min  |  Cook 12-15 min

The upgrade: a balanced sauce, a quick marinade, soft eggs, and
wok hei -- hot, fast frying so every grain stays separate and smoky.
"""

SAUCE = """\
SAUCE -- mix in a small bowl first
--------------------------------
- 2 tbsp kecap manis (sweet soy sauce)
- 1 tbsp light soy sauce
- 1 tbsp oyster sauce
- 1 tsp dark soy sauce (colour, not salt)
- 1 tsp toasted sesame oil
- 1 tsp sugar
- 1/2 tsp ground white pepper
- 1 tbsp water (optional, to loosen the mix)

RICE
----
- 400 g day-old cooked jasmine rice (about 3 cups), fridge-cold,
  clumps broken up with wet hands before it hits the wok
"""

PROTEIN = """\
PROTEIN -- marinate 10 minutes while you prep
----------------------------------------------
- 150 g chicken thigh, diced small (or 150 g peeled shrimp)
- 1 tsp light soy sauce
- 1 tsp cornstarch
- 1/2 tsp sesame oil

Toss the protein with the soy, cornstarch and sesame oil; the
starch coat keeps it juicy at high heat.
"""

VEGETABLES = """\
VEGETABLES
----------
- 1 small onion, diced
- 1 carrot, diced small (or 100 g frozen peas and carrots)
- 80 g peas (fresh or frozen, thawed)
- 3 spring onions, sliced -- whites and greens kept separate
"""

EGGS = """\
EGGS
----
- 2 large eggs, beaten with a pinch of salt
"""

AROMATICS = """\
AROMATICS AND OIL
-----------------
- 4 garlic cloves, minced
- 1 tbsp fresh ginger, minced
- 1 red chilli, sliced (optional, leave out for no heat)
- 2 tbsp neutral high-smoke-point oil (peanut or rice bran)
"""

STEPS = """\
METHOD -- time and heat for every step
--------------------------------------
 1. Prep (10 min, no heat). Mix the sauce, marinate the protein,
    beat the eggs, mince garlic and ginger, dice onion and carrot,
    separate spring onion whites from greens, break up the rice.
 2. Heat the wok (1 min, highest heat). Wok smoking hot, then
    1 tbsp oil, swirled to coat.
 3. Sear the protein (2-3 min, highest heat). Spread in one
    layer, leave 60 seconds to brown, then toss until just
    cooked. Remove to a plate.
 4. Scramble the eggs (1 min, medium-high heat). Add 1/2 tbsp
    oil, pour in the eggs, stir gently into large soft curds.
    Take them out still slightly glossy.
 5. Bloom the aromatics (30 seconds, highest heat). Remaining
    oil, then garlic, ginger, chilli and spring onion whites.
    Stir until fragrant, before the garlic colours.
 6. Cook the vegetables (1-2 min, highest heat). Onion and
    carrot first until translucent, then peas.
 7. Fry the rice (3-4 min, highest heat). Add all the rice.
    Press it against the wok, toss, then let it sit 20 seconds
    between tosses so the grains char lightly.
 8. Add the sauce (1 min, highest heat). Drizzle the sauce
    around the wok edge, not onto the rice, so it caramelises
    on the hot metal, then toss hard to coat evenly.
 9. Combine (1 min, highest heat). Return protein and eggs,
    add spring onion greens, toss everything together.
10. Rest and serve (1 min, heat off). Taste, adjust salt with
    a splash of light soy. Serve immediately.
"""

VARIATIONS = """\
TWO VARIATIONS
--------------
1. Smoky Seafood. Swap chicken for 150 g shrimp plus 100 g squid
   rings; add 1 tsp fish sauce to the sauce and finish with lime
   and extra chilli. Sear the seafood only 90 seconds.
2. Vegetarian Umami. Swap protein for 150 g firm tofu, cubed and
   pan-fried golden, plus 50 g sliced mushrooms fried with the
   vegetables. Use vegetarian mushroom sauce, not oyster sauce.
"""

TIPS = """\
THREE TIPS FOR SEPARATE, SMOKY RICE
------------------------------------
1. Use day-old, fridge-cold rice. Cold dry grains fry; fresh warm
   rice steams, sticks and turns to mush.
2. Keep the wok screaming hot and do not crowd it. Let the rice
   sit untouched for 20 seconds between tosses -- that contact
   time is where wok hei, the smoky char, is made.
3. Sauce around the edge, never on top of the rice, and never
   cover the wok. Sauce on hot metal caramelises before it coats;
   a lid traps steam, the enemy of separate grains.
"""

SECTIONS = (HEADER, SAUCE, PROTEIN, VEGETABLES, EGGS, AROMATICS,
            STEPS, VARIATIONS, TIPS)


def build_recipe():
    """Join every section into the single recipe text."""
    return "\n\n".join(section.strip() for section in SECTIONS)


def main():
    """Print the recipe, then best-effort write the same text to
    /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Always
    exits 0; a failed write never stops the printed recipe."""
    text = build_recipe()
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
