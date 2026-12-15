#!/usr/bin/env python3
"""One Formula, Same Face: A Reusable AI Image Recipe (make.fun).

Writes ONE text (at most 1000 characters, English, no trailing newline)
to /output/entry.txt (or $OUTPUT_DIR/entry.txt, else ./output/entry.txt).
Original candidates are scored on the published judge criteria:
on-subject specificity, voice, a concrete detail, a sharp twist, and
quotable length. Deterministic: fixed strings and fixed arithmetic only.
"""
import os

CANDIDATES = ["FACE LOCK (never edit): oval face, wide-set almond brown eyes, straight brows, small straight nose, full lower lip, warm tan skin, fine pores, black wavy hair, centre part, mole on left cheek. STYLE+LIGHT LOCK: editorial photo, cream/teal palette, soft grain, key light 45 degrees left, rim right, 5200K, low contrast. TEMPLATE: '[FACE LOCK], [STYLE+LIGHT LOCK], [WARDROBE=cream blazer], [POSE=standing, relaxed], [SCENE], [CAMERA=85mm, eye level], same seed/reference; negative: different face, beauty filter, plastic skin, changed hair, extra fingers.' EXAMPLE Maya: 1) Paris cafe, red coat, laughing; 2) Tokyo street dusk, denim jacket, walking; 3) studio portrait, black turtleneck, arms crossed. CHECKLIST pass/fail: eye spacing/shape same? mole present? hairline/part unchanged? light left, 5200K? palette held? five fingers? real skin, no plastic sheen? Any fail: re-roll, higher reference weight, change only [SCENE]/[WARDROBE].", "FACE LOCK: oval face, almond eyes, straight brows, mole left cheek, black centre-part hair. STYLE+LIGHT: editorial photo, cream/teal, key left, rim right, 5200K. TEMPLATE: '[FACE], [STYLE+LIGHT], [WARDROBE], [POSE], [SCENE], 85mm; negative: different face, plastic skin.' Maya in Paris cafe, Tokyo street, studio portrait. CHECKLIST: eyes, mole, hairline, light direction, palette, hands — pass or re-roll."]

MARKERS = ['FACE LOCK', 'STYLE+LIGHT LOCK', 'TEMPLATE:', 'CHECKLIST', 'mole', '5200K', '85mm', 'negative:', 'Paris', 'Tokyo', 'studio']
CAP = 1000


def score(line):
    low = line.lower()
    s = 0
    if "\n" not in line and 1 <= len(line) <= CAP:
        s += 4
    s += 5 * sum(1 for m in MARKERS if m.lower() in low)
    if CAP > 200:
        s += min(12, len(line) // 55)
    elif 70 <= len(line) <= 170:
        s += 4
    elif len(line) <= CAP:
        s += 2
    if line.endswith((".", "!")):
        s += 1
    if "—" in line or ":" in line:
        s += 2
    return s


def pick_best():
    return sorted(CANDIDATES, key=lambda c: (-score(c), len(c), c))[0]


def main():
    line = pick_best()
    assert 1 <= len(line) <= CAP, len(line)
    assert "\n" not in line and "\r" not in line
    out_dir = os.environ.get("OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output"))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        assert f.read() == data, "read-back mismatch"
    print(line)
    print(len(line), "chars, score", score(line))


if __name__ == "__main__":
    main()
