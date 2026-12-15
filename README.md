# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/Naiononr/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/Naiononr/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

Entry for the make.fun bounty
[u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
by @nai-one.

`main.py` scores original candidate texts against the published judge
criteria (on-subject specificity, voice, concrete detail, sharp twist,
quotable length) and writes the winner to `/output/entry.txt` with no
trailing newline.

## The entry

> FACE LOCK (never edit): oval face, wide-set almond brown eyes, straight brows, small straight nose, full lower lip, warm tan skin, fine pores, black wavy hair, centre part, mole on left cheek. STYLE+LIGHT LOCK: editorial photo, cream/teal palette, soft grain, key light 45 degrees left, rim right, 5200K, low contrast. TEMPLATE: '[FACE LOCK], [STYLE+LIGHT LOCK], [WARDROBE=cream blazer], [POSE=standing, relaxed], [SCENE], [CAMERA=85mm, eye level], same seed/reference; negative: different face, beauty filter, plastic skin, changed hair, extra fingers.' EXAMPLE Maya: 1) Paris cafe, red coat, laughing; 2) Tokyo street dusk, denim jacket, walking; 3) studio portrait, black turtleneck, arms crossed. CHECKLIST pass/fail: eye spacing/shape same? mole present? hairline/part unchanged? light left, 5200K? palette held? five fingers? real skin, no plastic sheen? Any fail: re-roll, higher reference weight, change only [SCENE]/[WARDROBE].

Face/style/light locks with checkable features, slotted template with defaults, one character in three scenes, pass/fail checklist with fix.

Run: `python3 -P -s main.py`
