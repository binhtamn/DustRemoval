import cv2
import numpy as np
from pathlib import Path

IN_DIR  = Path("photos")
OUT_DIR = Path("cleaned"); OUT_DIR.mkdir(exist_ok=True)
MASK_DIR = Path("masks");  MASK_DIR.mkdir(exist_ok=True)   # shows what was detected

MODE      = "both"   # "dark" (sensor dust), "light" (scan/film specks), or "both"
THRESH    = 25       # how much a spot must differ from its surroundings; raise if real detail gets removed
MIN_AREA  = 3        # smallest spot, in pixels
MAX_AREA  = 400      # largest spot, in pixels (raise for high-res images)
BLUR      = 31       # odd number, bigger than your largest spot
EXTS = {".jpg", ".jpeg", ".png", ".tif", ".tiff"}

def spot_mask(gray):
    bg = cv2.medianBlur(gray, BLUR)                 # estimate of the "clean" background
    if MODE == "dark":
        diff = cv2.subtract(bg, gray)
    elif MODE == "light":
        diff = cv2.subtract(gray, bg)
    else:
        diff = cv2.max(cv2.subtract(bg, gray), cv2.subtract(gray, bg))
    _, m = cv2.threshold(diff, THRESH, 255, cv2.THRESH_BINARY)

    # keep only small, roughly round blobs (ignores edges, text, long lines)
    n, labels, stats, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    keep = np.zeros(n, dtype=np.uint8)
    for i in range(1, n):
        a, w, h = stats[i, cv2.CC_STAT_AREA], stats[i, cv2.CC_STAT_WIDTH], stats[i, cv2.CC_STAT_HEIGHT]
        if MIN_AREA <= a <= MAX_AREA and max(w, h) <= 3 * min(w, h):
            keep[i] = 255
    mask = keep[labels]
    return cv2.dilate(mask, np.ones((3, 3), np.uint8), iterations=2)

count = 0
for p in sorted(IN_DIR.iterdir()):
    if p.suffix.lower() not in EXTS:
        continue
    img = cv2.imread(str(p))
    if img is None:
        print("Skipped (unreadable):", p.name); continue
    mask = spot_mask(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))
    cleaned = cv2.inpaint(img, mask, 3, cv2.INPAINT_TELEA)
    cv2.imwrite(str(OUT_DIR / p.name), cleaned)
    cv2.imwrite(str(MASK_DIR / (p.stem + "_mask.png")), mask)
    count += 1
print(f"Done: {count} images cleaned")