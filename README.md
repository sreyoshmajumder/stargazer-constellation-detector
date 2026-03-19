<!-- HEADER BANNER -->
<div align="center">

![Header](https://capsule-render.vercel.app/api?type=waving&color=0:00001a,30:0a0a2e,60:1a0a3e,100:050515&height=260&section=header&text=✨%20StarGazer&fontSize=60&fontColor=e2e8f0&fontAlignY=40&desc=Constellation%20Detector%20%7C%20Computer%20Vision%20%2B%20Geometry%20Matching%20%7C%20React%20%2B%20Flask%20%2B%20OpenCV&descAlignY=63&descColor=94a3b8&animation=fadeIn)

<br/>

[![Python](https://img.shields.io/badge/Python-3.8+-050515?style=for-the-badge&logo=python&logoColor=fbbf24)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-050515?style=for-the-badge&logo=flask&logoColor=e2e8f0)](https://flask.palletsprojects.com)
[![OpenCV](https://img.shields.io/badge/OpenCV-050515?style=for-the-badge&logo=opencv&logoColor=7dd3fc)](https://opencv.org)
[![React](https://img.shields.io/badge/React-050515?style=for-the-badge&logo=react&logoColor=61dafb)](https://react.dev)
[![Vite](https://img.shields.io/badge/Vite-050515?style=for-the-badge&logo=vite&logoColor=a78bfa)](https://vitejs.dev)
[![TailwindCSS](https://img.shields.io/badge/Tailwind%20CSS-050515?style=for-the-badge&logo=tailwindcss&logoColor=38bdf8)](https://tailwindcss.com)
[![NumPy](https://img.shields.io/badge/NumPy-050515?style=for-the-badge&logo=numpy&logoColor=7dd3fc)](https://numpy.org)

<br/>

> **✨ A full-stack astronomy web app — upload any night-sky photograph and the backend extracts bright star blobs using dual OpenCV detectors, computes the geometric triangle signature from the 3 brightest stars using the Law of Cosines, matches it against 21 constellation templates, then returns a confidence score, description, and a procedurally-generated SVG stick-figure diagram. Built with React + Tailwind for a space UI and Flask + OpenCV on the backend.**

<br/>

![Constellations](https://img.shields.io/badge/Constellations-21%20Templates-fbbf24?style=flat-square&labelColor=050515)
![Detection](https://img.shields.io/badge/Detection-Dual%20OpenCV%20%2B%20Triangle%20Geometry-7dd3fc?style=flat-square&labelColor=050515)
![Output](https://img.shields.io/badge/Output-Name%20%2B%20Description%20%2B%20SVG%20Diagram-a78bfa?style=flat-square&labelColor=050515)
![Confidence](https://img.shields.io/badge/Confidence-0–99%25%20Score-34d399?style=flat-square&labelColor=050515)

</div>

---

## 📋 Table of Contents

| | Section |
|---|---|
| 🌌 | [What It Does](#-what-it-does) |
| ✨ | [Features](#-features) |
| 🏗️ | [System Architecture](#-system-architecture) |
| 🔭 | [Computer Vision Pipeline](#-computer-vision-pipeline-utilspy) |
| ⭐ | [Star Detection — Dual Method](#-star-detection--dual-method) |
| 📐 | [Triangle Geometry Matching](#-triangle-geometry-matching) |
| 🌠 | [Constellation Catalogue](#-constellation-catalogue-21-templates) |
| 🎨 | [SVG Diagram Generation](#-procedural-svg-diagram-generation) |
| 🌐 | [Flask API](#-flask-api-apppy) |
| ⚛️ | [React Frontend](#-react-frontend) |
| 🗂️ | [Project Structure](#-project-structure) |
| 🚀 | [Quick Start](#-quick-start) |
| 🔭 | [Roadmap](#-future-roadmap) |

---

## 🌌 What It Does

<div align="center">

```
╔══════════════════════════════════════════════════════════════════════════╗
║                                                                          ║
║   Point your phone at the night sky. Take a photo. Upload it.            ║
║   StarGazer tells you exactly which constellation you're looking at.     ║
║                                                                          ║
║   HOW IT WORKS (in plain English):                                        ║
║                                                                          ║
║   1. 📸 You upload a night-sky JPEG/PNG                                  ║
║   2. 🔬 OpenCV finds the brightest star blobs in the image               ║
║   3. 📐 The 3 brightest stars form a triangle                            ║
║   4. 📏 All 3 interior angles are computed (Law of Cosines)              ║
║   5. 🗂️  These angles are compared to 21 constellation templates         ║
║   6. ✅ Best match wins → constellation name + confidence score          ║
║   7. 🖼️   An SVG stick-figure diagram is returned and rendered           ║
║   8. 📖 A description of the constellation is displayed                 ║
║                                                                          ║
╚══════════════════════════════════════════════════════════════════════════╝
```

</div>

---

## ✨ Features

| ⚡ Feature | 📋 Description |
|---|---|
| 🔬 **Dual Star Detector** | `SimpleBlobDetector` primary + Connected Components fallback — robust across image types |
| 📐 **Geometric Matching** | Triangle angles from top-3 brightest stars matched via Euclidean distance to templates |
| 📊 **Confidence Score** | `confidence = max(0, min(99, 100 - dist * 5.0))` — 0–99% match score |
| 🌠 **21 Constellations** | Orion, Ursa Major/Minor, Cassiopeia, Cygnus, Leo, Scorpius, Crux, and 13 more |
| 🎨 **Procedural SVG** | Each constellation has a programmatically generated glowing stick-figure diagram |
| 🌌 **Space UI** | React + Tailwind CSS dark space theme with glassmorphism cards |
| 🔧 **Debug Info** | Returns `stars_found`, `angles`, and `best_dist` for tuning and transparency |
| 🧹 **Auto Cleanup** | Uploaded image deleted from server after detection — no data retained |
| ⚡ **React + Vite** | Lightning-fast HMR dev server and optimised production builds |

---

## 🏗️ System Architecture

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║                    STARGAZER — COMPLETE SYSTEM ARCHITECTURE                   ║
╚═══════════════════════════════════════════════════════════════════════════════╝

  ┌──────────────────────────────────────────────────────────────────────────┐
  │                    FRONTEND  (React + Vite + Tailwind)                   │
  │                        http://127.0.0.1:5173                            │
  │                                                                          │
  │  ┌────────────────────┐  ┌────────────────────┐  ┌──────────────────┐  │
  │  │    App.jsx          │  │    Upload.jsx       │  │   Result.jsx     │  │
  │  │  (Router/State)    │  │  (Drag-drop UI)     │  │  (SVG + info)    │  │
  │  │  Manages:          │  │  FormData build     │  │  Renders:        │  │
  │  │  • result state    │  │  POST to /detect    │  │  • SVG diagram   │  │
  │  │  • loading state   │  │  Loading spinner    │  │  • Name          │  │
  │  │  • error state     │  │  Error handling     │  │  • Confidence %  │  │
  │  └────────────────────┘  └────────────────────┘  │  • Description   │  │
  │                                                    │  • Debug info    │  │
  │                                                    └──────────────────┘  │
  └────────────────────────────────┬─────────────────────────────────────────┘
                                   │  POST /detect
                                   │  multipart/form-data (image file)
                                   ▼
  ┌──────────────────────────────────────────────────────────────────────────┐
  │                   FLASK BACKEND  (app.py — 32 lines)                     │
  │                        http://127.0.0.1:5000                            │
  │                                                                          │
  │  POST /detect                                                            │
  │  ├── Validate: 'image' in request.files                                  │
  │  ├── secure_filename(file.filename)  ← werkzeug sanitization            │
  │  ├── file.save(UPLOAD_FOLDER / filename)                                 │
  │  ├── result = detect_constellation(filepath)  ──▶  utils.py            │
  │  ├── os.remove(filepath)  ← auto-cleanup                                │
  │  └── return jsonify(result)                                             │
  └────────────────────────────────┬─────────────────────────────────────────┘
                                   │  image filepath
                                   ▼
  ┌──────────────────────────────────────────────────────────────────────────┐
  │               COMPUTER VISION ENGINE  (utils.py — 128 lines)            │
  │                                                                          │
  │  detect_constellation(image_path)                                        │
  │  │                                                                       │
  │  ├── 1. cv2.imread() → cv2.cvtColor(BGR→GRAY) → GaussianBlur(σ=1.0)   │
  │  │                                                                       │
  │  ├── 2. _detect_stars_blob(gray)                                        │
  │  │      SimpleBlobDetector (blobColor=255, minArea=8, maxArea=4000)     │
  │  │      If < 3 stars found → fallback to:                              │
  │  │                                                                       │
  │  ├── 3. _detect_stars_cc(gray)                                          │
  │  │      99.2th percentile threshold → binary mask → connectedComponents │
  │  │      Filters: 3 ≤ area ≤ 6000 pixels                                │
  │  │                                                                       │
  │  ├── 4. stars.sort(key=brightness, reverse=True) → take top 3          │
  │  │                                                                       │
  │  ├── 5. _triangle_angles(p1, p2, p3)                                    │
  │  │      Law of Cosines → 3 interior angles (sorted ascending)           │
  │  │                                                                       │
  │  ├── 6. Match against templates (constellation_data.py)                 │
  │  │      Euclidean distance in 3D angle-space                            │
  │  │      Threshold: dist < 15° → valid match                             │
  │  │                                                                       │
  │  └── 7. Return {constellation, description, diagram(SVG), confidence}  │
  └────────────────────────────────┬─────────────────────────────────────────┘
                                   │  imports
                                   ▼
  ┌──────────────────────────────────────────────────────────────────────────┐
  │          CONSTELLATION DATABASE  (constellation_data.py — 281 lines)    │
  │                                                                          │
  │  templates    → {name: (angle_A, angle_B, angle_C)}  (21 entries)      │
  │  descriptions → {name: "text description"}                              │
  │  diagrams     → {name: SVG string}  ← generated by _svg() function     │
  └──────────────────────────────────────────────────────────────────────────┘
```

---

## 🔭 Computer Vision Pipeline (`utils.py`)

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║               COMPLETE CV DETECTION PIPELINE — STEP BY STEP                  ║
╠═══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║  INPUT: Night-sky image (any resolution, JPEG/PNG)                            ║
║  ─────────────────────────────────────────────────────────────────────────   ║
║                                                                               ║
║  STAGE 1 ── PREPROCESSING                                                     ║
║  img  = cv2.imread(image_path)                                               ║
║  gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)                                ║
║  gray = cv2.GaussianBlur(gray, (0, 0), sigmaX=1.0)                          ║
║         └── Removes sensor noise while preserving star point sources         ║
║                                                                               ║
║  STAGE 2A ── PRIMARY DETECTOR: SimpleBlobDetector                            ║
║  ─────────────────────────────────────────────────────────────────────────   ║
║  params.filterByColor  = True                                                ║
║  params.blobColor      = 255       ← bright white blobs only                ║
║  params.minThreshold   = 120       ← ignore dim background pixels           ║
║  params.maxThreshold   = 255       ← up to pure white                       ║
║  params.thresholdStep  = 5         ← granularity of threshold sweep         ║
║  params.filterByArea   = True                                                ║
║  params.minArea        = 8         ← minimum 8px² (removes noise)           ║
║  params.maxArea        = 4000      ← maximum 4000px² (rejects large blobs)  ║
║  params.filterByCircularity = False  ← stars can be non-circular            ║
║  params.filterByConvexity   = False  ← no convexity constraint              ║
║  params.filterByInertia     = False  ← no shape constraint                  ║
║                                                                               ║
║  For each keypoint:  x,y = int(k.pt[0]), int(k.pt[1])                      ║
║                      b   = _score_brightness(gray, x, y, r=10)             ║
║  └── brightness = sum of pixel values in 21×21 patch around star           ║
║                                                                               ║
║  STAGE 2B ── FALLBACK DETECTOR: Connected Components                         ║
║  (triggered if blob detector finds < 3 stars)                               ║
║  ─────────────────────────────────────────────────────────────────────────   ║
║  blur = cv2.GaussianBlur(gray, (0,0), 1.2)                                  ║
║  thr  = np.percentile(blur, 99.2)   ← top 0.8% brightest pixels            ║
║  _, bw = cv2.threshold(blur, thr, 255, cv2.THRESH_BINARY)                  ║
║  bw = cv2.morphologyEx(bw, MORPH_OPEN, 3×3 kernel)  ← remove noise dots   ║
║  num, labels, stats, centroids = cv2.connectedComponentsWithStats(bw)      ║
║  Filter: 3 ≤ CC_STAT_AREA ≤ 6000 pixels                                    ║
║  Brightness scored same as blob method                                       ║
║                                                                               ║
║  STAGE 3 ── SELECT TOP 3 BRIGHTEST STARS                                     ║
║  ─────────────────────────────────────────────────────────────────────────   ║
║  stars.sort(key=lambda s: s[2], reverse=True)                               ║
║  (x1,y1,_), (x2,y2,_), (x3,y3,_) = stars[:3]                             ║
║                                                                               ║
║  STAGE 4 ── COMPUTE TRIANGLE ANGLES (Law of Cosines)                         ║
║  ─────────────────────────────────────────────────────────────────────────   ║
║  a = dist(p2, p3)  =  √[(x3-x2)² + (y3-y2)²]                             ║
║  b = dist(p1, p3)  =  √[(x3-x1)² + (y3-y1)²]                             ║
║  c = dist(p1, p2)  =  √[(x2-x1)² + (y2-y1)²]                             ║
║                                                                               ║
║  Guard: min(a, b, c) < 20 px  →  degenerate triangle → return None         ║
║                                                                               ║
║  cosA = (b² + c² - a²) / (2bc)                                              ║
║  cosB = (a² + c² - b²) / (2ac)                                              ║
║  cosC = (a² + b² - c²) / (2ab)                                              ║
║                                                                               ║
║  Guard: any |cos| > 1.0  →  numerical instability → return None            ║
║                                                                               ║
║  A = arccos(cosA) × (180/π)                                                  ║
║  B = arccos(cosB) × (180/π)                                                  ║
║  C = arccos(cosC) × (180/π)                                                  ║
║                                                                               ║
║  observed = tuple(sorted([A, B, C]))  ← sort to make rotation-invariant    ║
║                                                                               ║
║  STAGE 5 ── TEMPLATE MATCHING (Euclidean Distance in Angle-Space)            ║
║  ─────────────────────────────────────────────────────────────────────────   ║
║  For each (name, template_angles) in templates.items():                     ║
║    d = ||observed - template_angles||₂                                      ║
║      = √[(A_obs - A_tmpl)² + (B_obs - B_tmpl)² + (C_obs - C_tmpl)²]      ║
║    if d < min_dist: best_match = name                                       ║
║                                                                               ║
║  Threshold: min_dist >= 15°  →  "No matching constellation found"           ║
║                                                                               ║
║  STAGE 6 ── CONFIDENCE CALCULATION                                            ║
║  ─────────────────────────────────────────────────────────────────────────   ║
║  confidence = max(0.0, min(99.0, 100.0 - min_dist * 5.0))                  ║
║                                                                               ║
║  dist = 0°  → confidence = 100% (capped at 99%)  ← perfect match           ║
║  dist = 10° → confidence = 50%                   ← good match              ║
║  dist = 14° → confidence = 30%                   ← weak match              ║
║  dist ≥ 15° → no match returned                                              ║
║                                                                               ║
║  OUTPUT: { "constellation": "Orion",                                         ║
║            "description":   "...",                                           ║
║            "diagram":       "<svg>...</svg>",                                ║
║            "confidence":    82.5,                                            ║
║            "debug": { "stars_found": 7,                                     ║
║                        "angles": (38.2, 61.8, 80.0),                       ║
║                        "best_dist": 3.5 } }                                 ║
╚═══════════════════════════════════════════════════════════════════════════════╝
```

---

## ⭐ Star Detection — Dual Method

```
  WHY TWO DETECTORS?
  ════════════════════════════════════════════════════════════════════════

  Different night-sky photos have very different characteristics:
  ┌────────────────────────────────────┬────────────────────────────────────┐
  │  SimpleBlobDetector (Primary)      │  Connected Components (Fallback)   │
  ├────────────────────────────────────┼────────────────────────────────────┤
  │  Works best on:                    │  Works best on:                    │
  │  • Sharp, well-focused stars       │  • Blurry or diffused stars        │
  │  • High-contrast dark backgrounds  │  • Urban light-polluted skies      │
  │  • Minimal noise                   │  • Lower quality phone camera shots│
  │                                    │                                    │
  │  Params:                           │  Params:                           │
  │  blobColor=255 (bright)            │  99.2th percentile threshold       │
  │  minArea=8, maxArea=4000           │  Morphological OPEN (noise removal)│
  │  threshold sweep: 120→255, step=5  │  Area filter: 3–6000px²           │
  └────────────────────────────────────┴────────────────────────────────────┘

  BRIGHTNESS SCORING — _score_brightness(gray, x, y, r=10):
  ──────────────────────────────────────────────────────────────────────
  patch = gray[y-r:y+r+1, x-r:x+r+1]   ← 21×21 pixel window
  score = float(patch.sum())            ← sum of all pixel values
  Higher sum = brighter star = higher priority

  DECISION FLOW:
  ──────────────────────────────────────────────────────────────────────
  Blob detection
        │
        ├── stars ≥ 3  →  use blob results  ✅
        │
        └── stars < 3  →  Connected Components fallback
                                │
                                ├── stars ≥ 3  →  use CC results  ✅
                                │
                                └── stars < 3  →  return error ❌
                                    "Insufficient stars detected (found N)"
```

---

## 📐 Triangle Geometry Matching

```
  THE CORE MATHEMATICAL IDEA
  ════════════════════════════════════════════════════════════════════════

  Any triangle's interior angles are:
  ✅  Scale-invariant      (same angles regardless of distance to stars)
  ✅  Translation-invariant (angles don't change if image is shifted)
  ✅  Rotation-invariant   (angles sorted → same result at any sky orientation)

  This makes them a robust "geometric fingerprint" for constellation shape.

  EXAMPLE — Orion Template: (38.2°, 61.8°, 80.0°)
  ─────────────────────────────────────────────────────────────────────
  Three brightest stars of Orion form an approximate
  38° / 62° / 80° triangle.
  If your image's top-3 stars form:  (39.1°, 60.9°, 80.0°)
  Distance = √[(39.1-38.2)² + (60.9-61.8)² + (80.0-80.0)²]
           = √[0.81 + 0.81 + 0]
           = √1.62  ≈  1.27°  →  confidence ≈ 93.6%

  MATCHING THRESHOLD TUNING:
  ─────────────────────────────────────────────────────────────────────
  Threshold:  min_dist < 15°  to count as a valid match
  This value is tunable in utils.py
  Lower threshold = more precise but fewer matches
  Higher threshold = more matches but more false positives

  If your detection isn't working:
  → Edit backend/utils.py → adjust min_dist comparison (default 15)
  → Or adjust SimpleBlobDetector params (minThreshold, minArea)
```

---

## 🌠 Constellation Catalogue (21 Templates)

<div align="center">

| 🌟 Constellation | 📐 Template Angles (°) | 🌌 Key Feature |
|---|---|---|
| **Orion** | 38.2, 61.8, 80.0 | Three belt stars — most recognised |
| **Ursa Major** | 50.1, 64.9, 65.0 | Big Dipper asterism |
| **Ursa Minor** | 46.0, 64.0, 70.0 | Contains Polaris (North Star) |
| **Cassiopeia** | 55.0, 62.5, 62.5 | Famous W-shape |
| **Cygnus** | 45.0, 67.5, 67.5 | Northern Cross pattern |
| **Lyra** | 44.0, 58.0, 78.0 | Vega — one of brightest stars |
| **Aquila** | 52.0, 60.0, 68.0 | Altair anchor star |
| **Leo** | 40.0, 70.0, 70.0 | Sickle + triangle body |
| **Virgo** | 41.0, 62.0, 77.0 | Spica brightest star |
| **Aries** | 48.0, 58.0, 74.0 | Simple chain of stars |
| **Taurus** | 36.0, 64.0, 80.0 | Aldebaran + Hyades cluster |
| **Gemini** | 49.0, 59.0, 72.0 | Castor and Pollux twin stars |
| **Canis Major** | 39.0, 60.0, 81.0 | Sirius — brightest star in sky |
| **Scorpius** | 34.0, 58.0, 88.0 | Curved hooked tail |
| **Sagittarius** | 42.0, 66.0, 72.0 | Teapot asterism |
| **Andromeda** | 47.0, 61.0, 72.0 | Long chain from Great Square |
| **Pegasus** | 50.0, 58.0, 72.0 | Great Square (4 bright stars) |
| **Perseus** | 43.0, 60.0, 77.0 | Branching chain |
| **Draco** | 45.0, 55.0, 80.0 | Winds around north celestial pole |
| **Crux** | 45.0, 67.5, 67.5 | Southern Cross — compact |
| **Aquarius** | 44.0, 63.0, 73.0 | Spread-out zodiac pattern |

</div>

---

## 🎨 Procedural SVG Diagram Generation

```python
# _svg() function in constellation_data.py
# Each constellation is defined by:
#   points: {label: (x, y)}  in a 520×520 viewBox
#   edges:  [(label_a, label_b), ...]  — stick-figure connections

# Node radius scales with connectivity:
deg = sum(1 for a, b in edges if a == k or b == k)
r   = 5.5 + min(3.0, deg * 0.6)   # bigger radius for hub stars

# SVG features:
# ✅ linearGradient  (accent_a → accent_b per constellation)
# ✅ feGaussianBlur + feMerge  (glow effect on all elements)
# ✅ stroke-linecap="round", stroke-linejoin="round"  (smooth lines)
# ✅ White filled circles for stars with glow
# ✅ Gradient stroked lines between connected stars
# ✅ aria-label for accessibility
# ✅ 520×520 viewBox (auto-scales to any container)
```

### Sample Colour Accents Per Constellation

```
  Orion          → #7dd3fc → #60a5fa   (icy blue)
  Ursa Major     → #a7f3d0 → #60a5fa   (mint + blue)
  Cassiopeia     → #fca5a5 → #93c5fd   (pink + blue)
  Cygnus         → #fde68a → #60a5fa   (golden + blue)
  Lyra           → #c4b5fd → #60a5fa   (violet + blue)
  Scorpius       → #fb7185 → #60a5fa   (coral + blue)
  Sagittarius    → #fde68a → #a78bfa   (gold + purple)
  Canis Major    → #86efac → #60a5fa   (green + blue)
  Crux           → #67e8f9 → #60a5fa   (cyan + blue)
  Gemini         → #93c5fd → #34d399   (blue + emerald)
```

---

## 🌐 Flask API (`app.py`)

```
  ENDPOINTS
  ════════════════════════════════════════════════════════════════════════

  GET  /
  ──────────────────────────────────────────────────────────────────────
  Returns: { "status": "ok", "hint": "POST an image to /detect" }
  Health-check endpoint

  POST /detect
  ──────────────────────────────────────────────────────────────────────
  Content-Type:  multipart/form-data
  Field:         image  (JPEG / PNG file)

  Processing:
  1. Validate: 'image' in request.files
  2. secure_filename()  ← werkzeug — prevents path traversal attacks
  3. file.save(UPLOAD_FOLDER / filename)
  4. detect_constellation(filepath)  → utils.py pipeline
  5. os.remove(filepath)  ← auto-cleanup after detection

  Success Response (200):
  {
    "constellation": "Orion",
    "description":   "Orion (the Hunter) is one of the most recognizable...",
    "diagram":       "<svg viewBox='0 0 520 520'>...</svg>",
    "confidence":    82.5,
    "debug": {
      "stars_found": 7,
      "angles":      [38.2, 61.8, 80.0],
      "best_dist":   3.5
    }
  }

  Error Responses:
  400  { "error": "No image uploaded" }
  400  { "error": "No selected file" }
  200  { "error": "Insufficient stars detected (found 2)" }
  200  { "error": "Could not form a stable triangle from detected stars" }
  200  { "error": "No matching constellation found",
         "debug": { "stars_found": 5, "angles": [...], "best_dist": 22.1 } }

  Server: host='0.0.0.0', port=5000, debug=True
  CORS: Flask-CORS(app)  ← allows all origins
```

---

## ⚛️ React Frontend

```
  COMPONENT TREE
  ════════════════════════════════════════════════════════════════════════

  main.jsx
  └── App.jsx  (root — manages result/loading/error state)
      ├── Upload.jsx  (shown when no result yet)
      │   ├── Drag-and-drop zone for night-sky image
      │   ├── File input fallback
      │   ├── Preview of selected image
      │   ├── [Detect] button → POST /detect
      │   └── Loading spinner while awaiting response
      │
      └── Result.jsx  (shown when detection succeeds)
          ├── Constellation name (large heading)
          ├── Confidence % badge
          ├── SVG diagram (rendered via dangerouslySetInnerHTML)
          ├── Description paragraph
          ├── Debug info accordion (stars found, angles, distance)
          └── [Try Another] button → reset state → show Upload

  STATE FLOW (App.jsx):
  ─────────────────────────────────────────────────────────────────────
  null  ──(file selected)──▶  [Upload shown]
            │
            └──(Detect clicked)──▶  loading=true
                    │
                    ├──(success)──▶  result = API response
                    │               loading=false  →  [Result shown]
                    │
                    └──(error)──▶   error = message
                                    loading=false  →  [Error shown]

  STYLING (Tailwind + Space Theme):
  ─────────────────────────────────────────────────────────────────────
  • Deep space dark background (bg-slate-900/950)
  • Glassmorphism cards (backdrop-blur, bg-white/5)
  • Star-scatter text effects
  • Gradient accents matching constellation accent colours
  • Responsive grid layout (single column mobile, two-column desktop)
```

---

## 🗂️ Project Structure

```
stargazer-constellation-detector/
│
├── 🐍 app.py                    # Flask server — 32 lines · 1 KB
│   ├── POST /detect             # Validate → save → detect → cleanup → return
│   └── GET  /                   # Health check
│
├── 🔭 utils.py                  # CV engine — 128 lines · 4.14 KB
│   ├── _score_brightness()      # 21×21 patch pixel sum
│   ├── _detect_stars_blob()     # OpenCV SimpleBlobDetector
│   ├── _detect_stars_cc()       # Connected Components fallback
│   ├── _triangle_angles()       # Law of Cosines → sorted angle tuple
│   └── detect_constellation()   # Full pipeline orchestrator
│
├── 🌠 constellation_data.py     # Database — 281 lines · 12.4 KB
│   ├── CONSTELLATIONS{}         # 21 constellations with points+edges+angles
│   ├── _svg()                   # Procedural SVG generator with glow effect
│   ├── templates{}              # {name: (angleA, angleB, angleC)}
│   ├── descriptions{}           # {name: "text description"}
│   └── diagrams{}               # {name: SVG string}
│
├── ⚛️  App.jsx                   # React root — state management
├── ⚛️  Upload.jsx                # Upload UI + drag-drop + fetch
├── ⚛️  Result.jsx                # Result display — SVG + info
├── ⚛️  main.jsx                  # React DOM entry point
│
├── 🌐 index.html                # Vite HTML shell
├── 🎨 index.css                 # Global styles + space theme
├── ⚙️  tailwind.config.js        # Tailwind configuration
├── ⚙️  vite.config.js            # Vite build configuration
│
├── 📦 package.json              # Node dependencies (React, Vite, Tailwind)
├── 📦 requirements.txt          # Python dependencies
└── 🗂️  uploads/                  # Temp folder (auto-created, auto-cleaned)
```

---

## 🚀 Quick Start

### Backend (Flask)

```bash
# Clone
git clone https://github.com/sreyoshmajumder/stargazer-constellation-detector.git
cd stargazer-constellation-detector

# Virtual env
python -m venv venv

# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Install
pip install -r requirements.txt
# Flask, flask-cors, opencv-python, numpy, werkzeug

# Run
python app.py
# → Backend running at http://127.0.0.1:5000
```

### Frontend (React + Vite)

```bash
# In a separate terminal (same directory)
npm install
npm run dev
# → Frontend running at http://127.0.0.1:5173
```

### Test the API Directly

```bash
# Using curl
curl -X POST http://127.0.0.1:5000/detect \
  -F "image=@/path/to/night_sky.jpg"

# Expected response:
# {
#   "constellation": "Orion",
#   "confidence": 82.5,
#   "description": "Orion (the Hunter)...",
#   "diagram": "<svg viewBox='0 0 520 520'>...</svg>",
#   "debug": { "stars_found": 7, "angles": [38.2, 61.8, 80.0] }
# }
```

### Tips for Better Detection

```
✅  High-contrast images — dark sky, bright star points
✅  Minimal cloud cover or atmospheric haze
✅  Avoid heavy light pollution from cities
✅  Long-exposure DSLR shots work best
⚙️  Tune: minThreshold in _detect_stars_blob() if blob detection is weak
⚙️  Tune: np.percentile(blur, 99.2) in _detect_stars_cc() for CC sensitivity
⚙️  Tune: min_dist >= 15 in detect_constellation() for match strictness
```

### Add a New Constellation

```python
# In constellation_data.py → CONSTELLATIONS dict:
"Libra": {
    "template_angles": (45.0, 65.0, 70.0),  # Tune from real images
    "description": "Libra (the Scales) is a zodiac constellation...",
    "points": {
        "a": (200, 200), "b": (300, 180), "c": (340, 260),
        "d": (260, 320), "e": (170, 290)
    },
    "edges": [("a","b"), ("b","c"), ("c","d"), ("d","e"), ("e","a")],
    "accent": ("#fcd34d", "#60a5fa")
},
# templates, descriptions, diagrams dicts are auto-built at bottom of file ✅
```

---

## 🔭 Future Roadmap

```
v1.0 ── CURRENT ─────────────────────────────────────────────────────────
  ✅  Dual OpenCV star detector (blob + connected components)
  ✅  Triangle geometry matching via Law of Cosines
  ✅  21 constellation templates with descriptions
  ✅  Procedural SVG stick-figure diagrams with glow effects
  ✅  Confidence scoring (0–99%)
  ✅  React + Tailwind space-themed frontend
  ✅  Debug info in API response for tuning

v2.0 ── BETTER DETECTION ────────────────────────────────────────────────
  🔲  Use 4+ stars (graph matching / geometric hashing) not just 3
  🔲  Integrate a real star catalog (HYG database / Hipparcos)
  🔲  Astrometric plate solving (WCS header extraction)
  🔲  Handle image rotation, flip, and partial sky coverage
  🔲  Multi-scale blob detection for different image resolutions

v3.0 ── RICHER EXPERIENCE ───────────────────────────────────────────────
  🔲  Star name labels overlaid on the uploaded photo
  🔲  Constellation boundary polygon overlay on image
  🔲  Animated SVG diagrams (stars twinkling)
  🔲  Sky atlas — browse all 88 IAU constellations
  🔲  AR mode: real-time constellation detection via camera stream

v4.0 ── DEPLOYMENT ──────────────────────────────────────────────────────
  🔲  Backend: Render / Fly.io deployment
  🔲  Frontend: Vercel / Netlify deployment
  🔲  Dockerize full stack
  🔲  Progressive Web App (PWA) for mobile offline use
```

---

## 🛠️ Tech Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-050515?style=for-the-badge&logo=python&logoColor=fbbf24)
![Flask](https://img.shields.io/badge/Flask-050515?style=for-the-badge&logo=flask&logoColor=e2e8f0)
![OpenCV](https://img.shields.io/badge/OpenCV-050515?style=for-the-badge&logo=opencv&logoColor=7dd3fc)
![NumPy](https://img.shields.io/badge/NumPy-050515?style=for-the-badge&logo=numpy&logoColor=7dd3fc)
![React](https://img.shields.io/badge/React-050515?style=for-the-badge&logo=react&logoColor=61dafb)
![Vite](https://img.shields.io/badge/Vite-050515?style=for-the-badge&logo=vite&logoColor=a78bfa)
![TailwindCSS](https://img.shields.io/badge/Tailwind%20CSS-050515?style=for-the-badge&logo=tailwindcss&logoColor=38bdf8)
![Flask-CORS](https://img.shields.io/badge/Flask--CORS-050515?style=for-the-badge&logo=flask&logoColor=94a3b8)

</div>

---

## 👨‍💻 Author

<div align="center">

**Built with 🌌 + 🔭 + ❤️ by [Sreyosh Majumder](https://github.com/sreyoshmajumder)**

[![GitHub](https://img.shields.io/badge/GitHub-sreyoshmajumder-050515?style=for-the-badge&logo=github&logoColor=e2e8f0)](https://github.com/sreyoshmajumder)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-050515?style=for-the-badge&logo=linkedin&logoColor=0077b5)](https://linkedin.com/in/YOUR_LINKEDIN)

> *"The night sky is the oldest map. Computer vision just learned to read it."*

</div>

---

## ⭐ Show Some Love

```
★  Star this repository
🍴  Fork it and add a new constellation or improve the geometry matching
🐛  Open issues to report detection failures with sample images
📢  Share with astronomy enthusiasts and CV developers
```

---

<div align="center">

![Footer](https://capsule-render.vercel.app/api?type=waving&color=0:050515,50:0a0a2e,100:00001a&height=120&section=footer&text=Look%20Up.%20Detect.%20Discover.&fontSize=18&fontColor=94a3b8&fontAlignY=65)

</div>
