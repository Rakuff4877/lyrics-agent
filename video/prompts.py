import random
from typing import Optional, Tuple

PROMPTS = [
    # --- WIND & FIELDS (3) ---
    (
        "Studio Ghibli animation style, 2D anime aesthetic, hand-painted watercolor backgrounds. "
        "A young woman stands on a hilltop in a vast green field, tall grass and wildflowers "
        "bending in waves around her, cel-shaded, soft painterly golden light, vivid saturated "
        "greens and yellows, fluid gentle motion, warm nostalgic atmosphere, slow pan across the landscape"
    ),
    (
        "Studio Ghibli animation style, 2D anime aesthetic, hand-painted watercolor backgrounds. "
        "Two silhouettes walking a winding dirt path through rolling countryside at dusk, glowing "
        "fireflies rising around them, cel-shaded, vivid orange and violet sky, soft diffused light, "
        "fluid motion, warm and wistful atmosphere, gentle slow push forward"
    ),
    (
        "Studio Ghibli animation style, 2D anime aesthetic, hand-painted watercolor backgrounds. "
        "A lone figure cycling down a quiet rural road flanked by tall sunlit trees, dappled light "
        "filtering through the canopy, cel-shaded, vivid greens and warm amber, glowing particles "
        "drifting through the air, fluid motion, nostalgic and peaceful, slow lateral drift"
    ),

    # --- SKY & WATER (4) ---
    (
        "Studio Ghibli animation style, 2D anime aesthetic, hand-painted watercolor backgrounds. "
        "Towering white cumulus clouds drifting slowly over a vast turquoise ocean, viewed from a "
        "grassy coastal cliff, a small figure sitting at the edge, cel-shaded, vivid saturated blues "
        "and greens, soft painterly light, fluid cloud motion, majestic and peaceful, slow aerial drift"
    ),
    (
        "Studio Ghibli animation style, 2D anime aesthetic, hand-painted watercolor backgrounds. "
        "Gentle rain falling on a still mountain lake at dusk, concentric ripples spreading across "
        "the mirror-like surface, cedar trees lining the shore, cel-shaded, muted indigo and soft "
        "teal palette, glowing lantern light reflecting on the water, fluid motion, melancholic and serene"
    ),
    (
        "Studio Ghibli animation style, 2D anime aesthetic, hand-painted watercolor backgrounds. "
        "Cherry blossom petals falling in slow motion through a bright spring afternoon, a stone "
        "bridge over a gentle stream, cel-shaded, vivid pink and white against a pale blue sky, "
        "soft diffused light, glowing particles drifting on a breeze, warm nostalgic atmosphere, slow upward tilt"
    ),
    (
        "Studio Ghibli animation style, 2D anime aesthetic, hand-painted watercolor backgrounds. "
        "A small wooden boat drifting through a luminous sea at night, bioluminescent waves glowing "
        "softly blue-green around the hull, a brilliant starfield above, cel-shaded, deep indigo and "
        "aquamarine palette, fluid gentle rocking motion, dreamlike and vast, slow pull back"
    ),

    # --- TOWN & ARCHITECTURE (2) ---
    (
        "Studio Ghibli animation style, 2D anime aesthetic, hand-painted watercolor backgrounds. "
        "A rain-slicked cobblestone street at night in a quiet European-style village, warm amber "
        "light spilling from bakery windows, a lone figure under an umbrella walking past paper "
        "lanterns, cel-shaded, vivid orange and deep navy palette, reflections shimmering on wet "
        "stones, fluid gentle motion"
    ),
    (
        "Studio Ghibli animation style, 2D anime aesthetic, hand-painted watercolor backgrounds. "
        "Rooftops of a hillside town at golden hour, laundry lines strung between terracotta "
        "buildings, a cat sitting on a warm tile roof watching the sunset, cel-shaded, vivid warm "
        "orange and soft rose palette, gentle breeze moving the laundry, hand-painted sky with "
        "dramatic clouds, slow aerial glide"
    ),

    # --- COZY INTERIORS & INTIMATE MOMENTS (3) ---
    (
        "Studio Ghibli animation style, 2D anime aesthetic, hand-painted watercolor backgrounds. "
        "A cozy attic bedroom at dusk, warm candlelight flickering on stacked books and a wooden "
        "desk, rain pattering against a round window, a figure reading wrapped in a blanket, "
        "cel-shaded, deep amber and soft shadow palette, fluid flame motion, glowing warm light, "
        "deeply nostalgic and intimate"
    ),
    (
        "Studio Ghibli animation style, 2D anime aesthetic, hand-painted watercolor backgrounds. "
        "A sunlit kitchen in the early morning, steam rising from a cast-iron kettle on a wood "
        "stove, light streaming through linen curtains onto a cluttered but welcoming counter, "
        "cel-shaded, vivid warm cream and soft green palette, fluid steam motion, peaceful and "
        "domestic, slow gentle zoom"
    ),
    (
        "Studio Ghibli animation style, 2D anime aesthetic, hand-painted watercolor backgrounds. "
        "A floating island drifting through a sea of clouds at twilight, ancient stone ruins "
        "overgrown with luminous moss and tiny glowing flowers, cel-shaded, vivid violet and soft "
        "gold palette, glowing particles rising upward, dreamlike and magical, fluid slow drift, "
        "wide establishing shot"
    ),
]


def select_prompt(seed: Optional[int] = None) -> Tuple[int, str]:
    """Return (index, prompt). Random by default; forced index with seed (0–11)."""
    if seed is not None:
        idx = seed % len(PROMPTS)
    else:
        idx = random.randint(0, len(PROMPTS) - 1)
    return idx, PROMPTS[idx]
