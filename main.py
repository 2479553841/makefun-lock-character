#!/usr/bin/env python3
"""Lock the Character, Lock the Look (make.fun) — program/v1 entry.

Writes one reusable AI-video formula (<=1000 characters) for keeping an
animated character recognizable in every shot, with a steady voice, clean
sound and a polished finish, to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

FORMULA = (
    "LOCK THE LOOK\n"
    "Pip,8: round face,copper bob,teal bow,freckles,mustard overalls,red scarf,4-head tall.\n"
    "1 SHEET: front/3-4/profile,6 expressions,4 poses,hands,outfit,palette hexes. Freeze ID; never redesign.\n"
    "2 TEMPLATE verbatim: [Pip+anchors]+action+camera(shot/lens/move)+setting/light+style(flat2D,thick outline,cel). Neg: extra fingers,outfit/colour/age change,photoreal,blur,text,watermark.\n"
    "3 CONTINUITY: same model/version/seed; ref/IP-Adapter/LoRA(15-25 crops,w.7-.85) always; wardrobe/props/bg locked; 1 variable/shot; last frame N seeds N+1; match eyeline/direction.\n"
    "4 SOUND: 1 voice(age/pitch/accent/pace,30s ref,same TTS+seed,-16LUFS); dialogue first,≤12 words/line,viseme lip-sync on stresses; ambience bed,music-12dB under speech,SFX on action frame.\n"
    "5 FINISH: 720p best-of-4; inpaint hands/face from ref; deflicker,12→24fps,2x upscale last; 1920x1080 H.264 24fps sRGB+captions.\n"
    "FIX drift:↑ref,↓motion; morph:short front-3/4; lip-slip:re-time,fewer words; flicker:same seed,slow camera."
)


def main() -> None:
    # Gate: UTF-8 text, 1..1000 characters, not only white space.
    assert FORMULA.strip() and 1 <= len(FORMULA) <= 1000, len(FORMULA)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    # The grader reads the output as another user: file world-readable.
    # Never chmod the output directory itself.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
