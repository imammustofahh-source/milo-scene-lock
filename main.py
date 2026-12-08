"""Write the scene-locked Milo animation formula entry to entry.txt."""

import os
from pathlib import Path

ENTRY = """SCENE-LOCKED MILO — a formula a studio can hand to any model.

CHARACTER LOCK (paste verbatim into every prompt): "Milo, a small round orange tabby cat, cream belly, one torn left ear tip, oversized amber eyes, teal knitted scarf with one loose thread, soft 3D storybook render, warm rim light, shallow depth of field." Never describe Milo fresh; a paraphrased cat is a different cat. Generate one hero reference sheet first (front, side, back, three expressions) and pass it as the image reference for every scene.

STYLE LOCK: "Rainy coastal town at dusk, wet cobblestones reflecting amber lantern light, teal-and-amber palette, gentle rain streaks, cinematic 16:9, no text, no watermark." Same negative prompt every time: no extra limbs, no second cat, no collar change, no daylight.

PROMPT TEMPLATE per scene: [STYLE LOCK] + [CHARACTER LOCK] + one action verb + one camera move + one emotion. Example: "...Milo trots left to right carrying a paper lantern in his mouth, slow tracking shot, determined." One action per generation; two actions is where continuity dies.

WORKFLOW: 1) Reference sheet, seed fixed. 2) Keyframe still per scene with image reference, approve stills before motion. 3) Animate approved stills image-to-video, 4-6s each, motion strength low (0.35) so the design holds. 4) Upscale, then grade once at the end, never per clip. 5) Sound last: rain bed at -24 LUFS, one soft piano motif, lantern paper rustle on every close-up, no dialogue.

SCENE MAP — Milo and the Rain Lantern: 1) Rainy street, Milo finds the unlit paper lantern under an awning, curious. 2) He carries it through puddles, reflections doubling the amber, determined. 3) Wind gust, scarf thread snags, lantern nearly tears, frightened — hold two seconds longer than comfortable. 4) A doorway of warm light; an old lighthouse keeper's hands relight the lantern, gentle. 5) Milo walks home, lantern glowing, rain easing, final frame mirrors scene 1 with the light on.

QUALITY RULES: If the ear tear or scarf vanishes, regenerate the still, never fix in motion. Keep every clip's first frame matching the previous clip's last frame composition. The lantern is the only warm light source until scene 4, so its glow reads as the story's heartbeat."""


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
