import cv2
import numpy as np
from constellation_data import templates, descriptions, diagrams

def _score_brightness(gray, x, y, r=8):
    h, w = gray.shape[:2]
    x0, x1 = max(0, x - r), min(w, x + r + 1)
    y0, y1 = max(0, y - r), min(h, y + r + 1)
    patch = gray[y0:y1, x0:x1]
    return float(patch.sum())

def _detect_stars_blob(gray):
    # SimpleBlobDetector: good for detecting small bright spots/blobs. [web:57]
    params = cv2.SimpleBlobDetector_Params()
    params.filterByColor = True
    params.blobColor = 255

    params.minThreshold = 120
    params.maxThreshold = 255
    params.thresholdStep = 5

    params.filterByArea = True
    params.minArea = 8
    params.maxArea = 4000

    params.filterByCircularity = False
    params.filterByConvexity = False
    params.filterByInertia = False

    detector = cv2.SimpleBlobDetector_create(params)
    keypoints = detector.detect(gray)

    stars = []
    for k in keypoints:
        x, y = int(k.pt[0]), int(k.pt[1])
        b = _score_brightness(gray, x, y, r=10)
        stars.append((x, y, b))
    return stars

def _detect_stars_cc(gray):
    # Connected components gives area + centroid stats. [web:55]
    blur = cv2.GaussianBlur(gray, (0, 0), 1.2)

    # Use a high threshold to keep only bright pixels
    thr = np.percentile(blur, 99.2)
    _, bw = cv2.threshold(blur, thr, 255, cv2.THRESH_BINARY)

    # Remove tiny noise
    bw = cv2.morphologyEx(bw, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8), iterations=1)

    num, labels, stats, centroids = cv2.connectedComponentsWithStats(bw, connectivity=8)
    stars = []
    for i in range(1, num):
        area = stats[i, cv2.CC_STAT_AREA]
        if 3 <= area <= 6000:
            cx, cy = centroids[i]
            x, y = int(cx), int(cy)
            b = _score_brightness(blur, x, y, r=10)
            stars.append((x, y, b))
    return stars

def _triangle_angles(p1, p2, p3):
    p1, p2, p3 = np.array(p1, float), np.array(p2, float), np.array(p3, float)

    def dist(a, b): return float(np.linalg.norm(a - b))
    a = dist(p2, p3)
    b = dist(p1, p3)
    c = dist(p1, p2)
    if min(a, b, c) < 20:
        return None

    cosA = (b*b + c*c - a*a) / (2*b*c)
    cosB = (a*a + c*c - b*b) / (2*a*c)
    cosC = (a*a + b*b - c*c) / (2*a*b)

    if not all(-1 <= x <= 1 for x in [cosA, cosB, cosC]):
        return None

    A = np.degrees(np.arccos(cosA))
    B = np.degrees(np.arccos(cosB))
    C = np.degrees(np.arccos(cosC))
    return tuple(sorted([float(A), float(B), float(C)]))

def detect_constellation(image_path):
    img = cv2.imread(image_path)
    if img is None:
        return {"error": "Could not read image"}

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (0, 0), 1.0)

    stars = _detect_stars_blob(gray)
    if len(stars) < 3:
        stars = _detect_stars_cc(gray)

    if len(stars) < 3:
        return {"error": f"Insufficient stars detected (found {len(stars)})"}

    # Pick top 3 brightest
    stars.sort(key=lambda s: s[2], reverse=True)
    (x1, y1, _), (x2, y2, _), (x3, y3, _) = stars[:3]
    observed = _triangle_angles((x1, y1), (x2, y2), (x3, y3))
    if observed is None:
        return {"error": "Could not form a stable triangle from detected stars"}

    min_dist = float("inf")
    best_match = None
    for name, temp_angles in templates.items():
        d = float(np.linalg.norm(np.array(observed) - np.array(temp_angles)))
        if d < min_dist:
            min_dist = d
            best_match = name

    # Match threshold (tuneable)
    if best_match is None or min_dist >= 15:
        return {
            "error": "No matching constellation found",
            "debug": {"stars_found": len(stars), "angles": observed, "best_dist": min_dist}
        }

    confidence = max(0.0, min(99.0, 100.0 - min_dist * 5.0))
    return {
        "constellation": best_match,
        "description": descriptions.get(best_match, ""),
        "diagram": diagrams.get(best_match, ""),
        "confidence": confidence,
        "debug": {"stars_found": len(stars), "angles": observed, "best_dist": min_dist}
    }
