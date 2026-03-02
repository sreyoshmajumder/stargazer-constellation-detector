# backend/constellation_data.py
# Expanded constellation set + programmatic SVG generation for diagrams.

from __future__ import annotations

DEFAULT_MATCH_THRESHOLD_DEG = 15.0

VIEWBOX = 520

def _svg(points: dict[str, tuple[float, float]],
         edges: list[tuple[str, str]],
         title: str,
         accent_a: str = "#7dd3fc",
         accent_b: str = "#60a5fa") -> str:
    # points: dict key->(x,y) in [0..VIEWBOX]
    # edges: list of (key1, key2)
    # returns an SVG string
    def esc(s: str) -> str:
        return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

    lines = []
    for a, b in edges:
        if a in points and b in points:
            x1, y1 = points[a]
            x2, y2 = points[b]
            lines.append(f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" />')

    dots = []
    for k, (x, y) in points.items():
        # simple “importance”: if connected a lot, make it bigger
        deg = sum(1 for a, b in edges if a == k or b == k)
        r = 5.5 + min(3.0, deg * 0.6)
        dots.append(f'ircle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" />')

    return f"""
<svg viewBox="0 0 {VIEWBOX} {VIEWBOX}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(title)} diagram">
  <defs>
    earGradient id="g" x1="0" x2="1">
      <stop offset="0" stop-color="{accent_a}" stop-opacity="0.95"/>
      <stop offset="1" stop-color="{accent_b}" stop-opacity="0.95"/>
    </linearGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="2.6" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>

  <g fill="none" stroke="url(#g)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"
     filter="url(#glow)" opacity="0.95">
    {"".join(lines)}
  </g>

  <g fill="#ffffff" filter="url(#glow)" opacity="0.98">
    {"".join(dots)}
  </g>
</svg>
""".strip()


# --------------------------------------------------------------------------------------
# Constellations registry
# template_angles are DEMO defaults for your current matcher (top-3 bright stars triangle).
# If you want accuracy on real photos, tune these templates using known bright-star triangles.
# --------------------------------------------------------------------------------------

CONSTELLATIONS: dict[str, dict] = {
    "Orion": {
        "template_angles": (38.2, 61.8, 80.0),
        "description": (
            "Orion (the Hunter) is one of the most recognizable constellations, often identified by three belt stars."
        ),
        "points": {
            "a": (160, 140), "b": (260, 110), "c": (360, 150),
            "d": (220, 250), "e": (270, 245), "f": (320, 255),
            "g": (190, 320), "h": (240, 430),
            "i": (350, 320), "j": (300, 440),
            "k": (275, 340), "l": (265, 410),
        },
        "edges": [
            ("a","b"), ("b","c"),
            ("d","e"), ("e","f"),
            ("b","e"),
            ("a","g"), ("g","h"),
            ("c","i"), ("i","j"),
            ("e","k"), ("k","l"),
        ],
        "accent": ("#7dd3fc", "#60a5fa")
    },

    "Ursa Major": {
        "template_angles": (50.1, 64.9, 65.0),
        "description": "Ursa Major (the Great Bear) contains the Big Dipper asterism used to find Polaris.",
        "points": {
            "a": (140, 170), "b": (210, 140), "c": (280, 170), "d": (250, 250),
            "e": (345, 160), "f": (400, 200), "g": (420, 265),
        },
        "edges": [("a","b"), ("b","c"), ("c","d"), ("d","a"), ("c","e"), ("e","f"), ("f","g")],
        "accent": ("#a7f3d0", "#60a5fa")
    },

    "Ursa Minor": {
        "template_angles": (46.0, 64.0, 70.0),
        "description": "Ursa Minor (the Little Bear) contains Polaris at the end of its handle.",
        "points": {
            "a": (170, 170), "b": (235, 145), "c": (300, 170), "d": (285, 240),
            "e": (250, 285), "f": (210, 260), "g": (345, 135),
        },
        "edges": [("a","b"), ("b","c"), ("c","d"), ("d","e"), ("e","f"), ("f","a"), ("c","g")],
        "accent": ("#93c5fd", "#22d3ee")
    },

    "Cassiopeia": {
        "template_angles": (55.0, 62.5, 62.5),
        "description": "Cassiopeia (the Queen) is famous for its W-shaped pattern in northern skies.",
        "points": {"a": (120, 200), "b": (190, 140), "c": (260, 210), "d": (330, 140), "e": (400, 200)},
        "edges": [("a","b"), ("b","c"), ("c","d"), ("d","e")],
        "accent": ("#fca5a5", "#93c5fd")
    },

    "Cygnus": {
        "template_angles": (45.0, 67.5, 67.5),
        "description": "Cygnus (the Swan) is often recognized by the Northern Cross pattern.",
        "points": {
            "a": (260, 90), "b": (260, 230), "c": (260, 420),
            "d": (130, 230), "e": (390, 230), "f": (190, 170), "g": (330, 170),
        },
        "edges": [("a","b"), ("b","c"), ("d","b"), ("b","e"), ("a","f"), ("a","g")],
        "accent": ("#fde68a", "#60a5fa")
    },

    "Lyra": {
        "template_angles": (44.0, 58.0, 78.0),
        "description": "Lyra (the Lyre) is a small constellation; Vega is one of the brightest stars in the sky.",
        "points": {"a": (300, 160), "b": (240, 220), "c": (310, 240), "d": (350, 220), "e": (300, 290)},
        "edges": [("a","b"), ("a","c"), ("a","d"), ("b","e"), ("c","e"), ("d","e")],
        "accent": ("#c4b5fd", "#60a5fa")
    },

    "Aquila": {
        "template_angles": (52.0, 60.0, 68.0),
        "description": "Aquila (the Eagle) is a summer constellation; Altair is its bright anchor star.",
        "points": {"a": (260, 190), "b": (180, 240), "c": (330, 240), "d": (220, 310), "e": (300, 310)},
        "edges": [("a","b"), ("a","c"), ("b","d"), ("c","e"), ("d","e")],
        "accent": ("#67e8f9", "#60a5fa")
    },

    "Leo": {
        "template_angles": (40.0, 70.0, 70.0),
        "description": "Leo (the Lion) is a spring constellation; its stars form a sickle plus a triangle body.",
        "points": {
            "a": (150, 210), "b": (190, 160), "c": (245, 150), "d": (285, 180),
            "e": (270, 235), "f": (225, 255), "g": (185, 245),
            "h": (360, 260), "i": (330, 350), "j": (410, 330)
        },
        "edges": [("a","b"), ("b","c"), ("c","d"), ("d","e"), ("e","f"), ("f","g"), ("e","h"), ("h","i"), ("i","e"), ("i","j")],
        "accent": ("#c4b5fd", "#60a5fa")
    },

    "Virgo": {
        "template_angles": (41.0, 62.0, 77.0),
        "description": "Virgo is a large zodiac constellation; Spica is its brightest star.",
        "points": {"a": (170, 170), "b": (240, 140), "c": (300, 170), "d": (340, 240), "e": (290, 320), "f": (220, 300)},
        "edges": [("a","b"), ("b","c"), ("c","d"), ("d","e"), ("e","f"), ("f","a"), ("c","f")],
        "accent": ("#a5b4fc", "#60a5fa")
    },

    "Aries": {
        "template_angles": (48.0, 58.0, 74.0),
        "description": "Aries (the Ram) is a small zodiac constellation with a simple chain of stars.",
        "points": {"a": (170, 250), "b": (260, 220), "c": (345, 255), "d": (420, 300)},
        "edges": [("a","b"), ("b","c"), ("c","d")],
        "accent": ("#fdba74", "#60a5fa")
    },

    "Taurus": {
        "template_angles": (36.0, 64.0, 80.0),
        "description": "Taurus (the Bull) includes the bright star Aldebaran and the Hyades region.",
        "points": {"a": (210, 210), "b": (280, 180), "c": (350, 210), "d": (260, 260), "e": (310, 300), "f": (200, 290)},
        "edges": [("a","b"), ("b","c"), ("b","d"), ("d","e"), ("d","f")],
        "accent": ("#fda4af", "#60a5fa")
    },

    "Gemini": {
        "template_angles": (49.0, 59.0, 72.0),
        "description": "Gemini (the Twins) features two bright stars often drawn as parallel lines (Castor and Pollux).",
        "points": {"a": (210, 120), "b": (310, 120), "c": (190, 220), "d": (330, 220), "e": (210, 330), "f": (310, 330)},
        "edges": [("a","c"), ("c","e"), ("b","d"), ("d","f"), ("c","d")],
        "accent": ("#93c5fd", "#34d399")
    },

    "Canis Major": {
        "template_angles": (39.0, 60.0, 81.0),
        "description": "Canis Major (the Greater Dog) contains Sirius, the brightest star in the night sky.",
        "points": {"a": (170, 220), "b": (260, 170), "c": (360, 220), "d": (320, 320), "e": (210, 330), "f": (120, 300)},
        "edges": [("a","b"), ("b","c"), ("c","d"), ("d","e"), ("e","a"), ("e","f")],
        "accent": ("#86efac", "#60a5fa")
    },

    "Scorpius": {
        "template_angles": (34.0, 58.0, 88.0),
        "description": "Scorpius (the Scorpion) is a curved chain of stars with a hooked tail.",
        "points": {"a": (160, 140), "b": (220, 190), "c": (260, 250), "d": (240, 320), "e": (200, 380), "f": (260, 420), "g": (330, 400)},
        "edges": [("a","b"), ("b","c"), ("c","d"), ("d","e"), ("e","f"), ("f","g")],
        "accent": ("#fb7185", "#60a5fa")
    },

    "Sagittarius": {
        "template_angles": (42.0, 66.0, 72.0),
        "description": "Sagittarius (the Archer) is often drawn as the 'teapot' star pattern.",
        "points": {
            "a": (190, 260), "b": (240, 220), "c": (300, 240), "d": (340, 280),
            "e": (310, 330), "f": (250, 340), "g": (230, 290)
        },
        "edges": [("a","b"), ("b","c"), ("c","d"), ("d","e"), ("e","f"), ("f","g"), ("g","a"), ("c","e")],
        "accent": ("#fde68a", "#a78bfa")
    },

    "Andromeda": {
        "template_angles": (47.0, 61.0, 72.0),
        "description": "Andromeda is commonly drawn as a long chain of stars extending from the Great Square area.",
        "points": {"a": (120, 260), "b": (220, 230), "c": (320, 260), "d": (420, 220), "e": (470, 180)},
        "edges": [("a","b"), ("b","c"), ("c","d"), ("d","e")],
        "accent": ("#a5b4fc", "#60a5fa")
    },

    "Pegasus": {
        "template_angles": (50.0, 58.0, 72.0),
        "description": "Pegasus is known for the Great Square (four bright stars forming a large quadrilateral).",
        "points": {"a": (160, 170), "b": (360, 170), "c": (360, 360), "d": (160, 360), "e": (430, 250)},
        "edges": [("a","b"), ("b","c"), ("c","d"), ("d","a"), ("b","e")],
        "accent": ("#93c5fd", "#22d3ee")
    },

    "Perseus": {
        "template_angles": (43.0, 60.0, 77.0),
        "description": "Perseus is a northern constellation often drawn as a branching chain of stars.",
        "points": {"a": (220, 150), "b": (280, 180), "c": (240, 240), "d": (310, 260), "e": (200, 320), "f": (260, 360)},
        "edges": [("a","b"), ("b","c"), ("c","e"), ("c","d"), ("e","f"), ("d","f")],
        "accent": ("#c4b5fd", "#60a5fa")
    },

    "Draco": {
        "template_angles": (45.0, 55.0, 80.0),
        "description": "Draco (the Dragon) winds around the north celestial pole in a long, curved figure.",
        "points": {"a": (140, 160), "b": (210, 140), "c": (280, 160), "d": (330, 210), "e": (300, 270), "f": (230, 300), "g": (170, 260)},
        "edges": [("a","b"), ("b","c"), ("c","d"), ("d","e"), ("e","f"), ("f","g"), ("g","a")],
        "accent": ("#86efac", "#60a5fa")
    },

    "Crux": {
        "template_angles": (45.0, 67.5, 67.5),
        "description": "Crux (the Southern Cross) is a compact cross-shaped constellation in southern skies.",
        "points": {"a": (260, 120), "b": (260, 400), "c": (160, 250), "d": (360, 250), "e": (290, 230)},
        "edges": [("a","b"), ("c","d"), ("e","a"), ("e","b")],
        "accent": ("#67e8f9", "#60a5fa")
    },

    "Aquarius": {
        "template_angles": (44.0, 63.0, 73.0),
        "description": "Aquarius (the Water Bearer) is a zodiac constellation with a spread-out star pattern.",
        "points": {"a": (170, 210), "b": (240, 180), "c": (320, 200), "d": (360, 260), "e": (300, 320), "f": (220, 300)},
        "edges": [("a","b"), ("b","c"), ("c","d"), ("d","e"), ("e","f"), ("f","a"), ("c","f")],
        "accent": ("#93c5fd", "#34d399")
    },
}

# Build the structures expected by your backend
templates = {name: data["template_angles"] for name, data in CONSTELLATIONS.items()}
descriptions = {name: data["description"] for name, data in CONSTELLATIONS.items()}
diagrams = {
    name: _svg(
        points=data["points"],
        edges=data["edges"],
        title=name,
        accent_a=data.get("accent", ("#7dd3fc", "#60a5fa"))[0],
        accent_b=data.get("accent", ("#7dd3fc", "#60a5fa"))[1],
    )
    for name, data in CONSTELLATIONS.items()
}

CONSTELLATION_NAMES = sorted(CONSTELLATIONS.keys())
