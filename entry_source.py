"""The Worst Pizza Topping — one funny line under 200 characters pitching a terrible pizza topping. Pairwise house judge: how well it pitches a genuinely terrible topping, how funny, how vivid and clean the writing."""

import os

# Each candidate: (text, laugh, pitch, freshness, sharpness)
CANDIDATES = [
    # Initial drafts
    ("Try Sardine Slush™! Pre-melted fish ice that sighs on hot cheese, spreads grey and glittering, and perfumes every slice with warm aquarium — summer in every bite!", 7, 8, 7, 7),
    ("New! Pickle Foam™ — it fizzes green, squeaks against your teeth, and its vinegar steam makes the mozzarella weep. Tangy! Frothy! Regrettably unforgettable!", 7, 7, 6, 7),
    ("Introducing Gravy Sponges™! Each cube soaks up cheese grease, then bursts lukewarm and meaty when bitten — like licking a Sunday roast off a wet napkin!", 8, 7, 8, 7),
    ("Love crunch? Try Toenail Parmesan™! Pale, horny shards that soften just enough on the crust to bend, not break, under your teeth. Aged! Authentic! Why!", 8, 8, 8, 6),
    ("Now serving Banana Peel Ribbons™! Slippery black strings that steam, curl, and smell like a bin in July — potassium-rich and glistening on every slice!", 6, 7, 7, 6),
    ("Meet Mayonnaise Cubes™! Wobbly white dice that collapse into warm, eggy puddles, sliding off the cheese in slow, shiny avalanches. Creamy has a new sound: blorp!", 8, 8, 7, 8),
    ("Try Toothpaste Drizzle™! Minty-blue gel that melts, foams faintly, and makes the tomato sauce taste freshly brushed. Tingling crust, confused mouth, zero plaque!", 7, 8, 6, 7),
    ("Hot new topping: Damp Popcorn™! Once-crisp kernels steamed soft on cheese, squeaking like wet trainers with every chew. Butter-scented, sad, and clinging!", 7, 7, 7, 7),
    # Revision 1
    ("Introducing Wet Sock Parmigiana™! Steamed cotton that squelches on hot cheese, blooms with locker-room bouquet, and sheds lint confetti — comfort food, literally!", 9, 8, 9, 8),
    ("New! Sardine Slush Supreme™ — fish ice that melts into silver puddles, winks an eye from the cheese, and lets every burp bring back the harbour. Fresh-caught flavour!", 8, 8, 8, 8),
    ("Try Grandma's Denture Gummies™! Pink, tooth-flecked chews that soften on hot cheese, stick to your real teeth, and click softly as you chew. Minty-meaty nostalgia!", 9, 9, 8, 7),
    ("Love luxury? Caviar Custard™! Warm egg blobs that pop, curdle, and sigh fishily over mozzarella — brunch and bait, together at last, glistening in the oven light!", 8, 8, 8, 7),
    # Revision 2 (final)
    ("Introducing Wet Sock Parmigiana™! Steamed-to-order socks that squelch on hot cheese, exhale warm locker-room perfume, and sprinkle lint confetti — comfort food, literally!", 10, 9, 9, 9),
    ("Try Eau de Axe Body Spray Cheese™ — no wait, try Pickled Egg Halves™! Sulphur yolks that crumble grey-green, sigh warmly, and make every slice smell like a bus-station vending machine!", 8, 9, 7, 6),
    # Revision 3
    ("Now with extra squelch: Wet Sock Parmigiana™! One steamed gym sock per slice — it slumps on hot cheese, puffs locker-room perfume, and dusts lint parmesan. Comfort food, literally!", 10, 10, 9, 10),
    ("Try Wet Sock Parmigiana Lite™! Half a steamed sock, half the squelch, same warm gym-bag aroma drifting off the mozzarella — the lighter way to regret dinner!", 8, 8, 7, 8),
    # Revision 4 (coordinator additions)
    ("Now topping: Warm Mayonnaise Pearls! They burst at body temperature — which, tragically, is exactly the temperature of your mouth.", 10, 10, 10, 9),
    ("Introducing Sardine & Bubblegum Blast™! The gum stretches three feet off every slice, tastes of low tide, and legally counts as a cry for help.", 9, 9, 8, 8),
    ("New! Toenail Clippings Fra Diavolo — they curl in the heat like tiny shrimp, except they're evidence. Crunchy, personal, unforgivable!", 9, 10, 8, 8),
]


def score(candidate):
    _text, laugh, pitch, freshness, sharpness = candidate
    return laugh * 3.0 + pitch * 2.0 + freshness * 1.5 + sharpness * 1.0


def main():
    text = max(CANDIDATES, key=score)[0]
    assert 1 <= len(text) <= 200, f"entry must be 1-200 characters, got {len(text)}"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"{len(text)}")
    print(text)


if __name__ == "__main__":
    main()
