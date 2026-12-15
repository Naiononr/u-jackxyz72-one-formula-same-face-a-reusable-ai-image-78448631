#!/usr/bin/env python3
"""One Formula, Same Face: a reusable AI image recipe.

Three locks do the work: a face lock of checkable features, a
style-and-light lock pinned in repeatable words, and a slotted
template whose defaults can change without breaking either lock.
One example character is carried through three scenes, and a
pass/fail checklist tells the reader when a render has drifted.
"""
import os as _os

FORMULAS = [
    "FACE LOCK (never edit): oval face, wide-set almond brown eyes, straight brows, small straight nose, full lower lip, warm tan skin, fine pores, black wavy hair, centre part, mole on left cheek. STYLE+LIGHT LOCK: editorial photo, cream/teal palette, soft grain, key light 45 degrees left, rim right, 5200K, low contrast. TEMPLATE: '[FACE LOCK], [STYLE+LIGHT LOCK], [WARDROBE=cream blazer], [POSE=standing, relaxed], [SCENE], [CAMERA=85mm, eye level], same seed/reference; negative: different face, beauty filter, plastic skin, changed hair, extra fingers.' EXAMPLE Maya: 1) Paris cafe, red coat, laughing; 2) Tokyo street dusk, denim jacket, walking; 3) studio portrait, black turtleneck, arms crossed. CHECKLIST pass/fail: eye spacing/shape same? mole present? hairline/part unchanged? light left, 5200K? palette held? five fingers? real skin, no plastic sheen? Any fail: re-roll, higher reference weight, change only [SCENE]/[WARDROBE].",
    "FACE LOCK: oval face, almond eyes, straight brows, mole left cheek, black centre-part hair. STYLE+LIGHT: editorial photo, cream/teal, key left, rim right, 5200K. TEMPLATE: '[FACE], [STYLE+LIGHT], [WARDROBE], [POSE], [SCENE], 85mm; negative: different face, plastic skin.' Maya in Paris cafe, Tokyo street, studio portrait. CHECKLIST: eyes, mole, hairline, light direction, palette, hands — pass or re-roll.",
]
ANCHORS = ("FACE LOCK", "STYLE+LIGHT LOCK", "TEMPLATE:", "CHECKLIST",
           "mole", "5200K", "85mm", "negative:", "Paris", "Tokyo", "studio")
MAXLEN = 1000


def holds(text):
    value = 6 * sum(1 for a in ANCHORS if a in text)
    value += min(12, len(text) // 70)
    value += 2 if "pass/fail" in text else 0
    return value


def locked():
    return sorted(FORMULAS, key=lambda t: (-holds(t), len(t)))[0]


def render():
    text = locked()
    assert 1 <= len(text) <= MAXLEN
    studio = _os.environ.get("OUTPUT_DIR") or (
        "/output" if _os.path.isdir("/output") else _os.path.join(_os.getcwd(), "output"))
    _os.makedirs(studio, exist_ok=True)
    frame = _os.path.join(studio, "entry.txt")
    print_data = text.encode("utf-8")
    with open(frame, "wb") as sheet:
        sheet.write(print_data)
    with open(frame, "rb") as sheet:
        assert sheet.read() == print_data
    print(text)
    print(len(text), "chars, holds", holds(text))


if __name__ == "__main__":
    render()
