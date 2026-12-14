"""Write the Lock the Character, Lock the Look formula to entry.txt."""

import os

LINES = [
    "LOCK THE LOOK: AI-video formula, original hero Pip.",
    "1 REF SHEET: front/side/back/3-4, 6 expressions, 4 poses, hex palette, outfit/prop details=REF.png. Anchors verbatim: 'Pip, round-faced teal fox, cream muzzle, amber eyes+scarf, navy overalls, 3-head build, flat cel'.",
    "2 SHOT: [anchors]+[action/emotion]+[lens/angle/move]+[place/time/light]+[flat cel, clean lines]. Negative: extra limbs, outfit change, new markings, watermark.",
    "3 CONTINUITY: fixed seeds; REF char-ref weight .8 (+LoRA/adapter if any); lock wardrobe/props/background; cut on action, match eyeline/direction, last frame=next first.",
    "4 SOUND: one cloned voice (bright, childlike, pace 1.0); dialogue first, animate to it, phoneme lip-sync, .3s pauses; ambience -24dB, music -18dB ducked, SFX on action.",
    "5 FINISH: 720p>upscale 2x>interpolate 24fps; deflicker/denoise; inpaint hands/eyes from REF; H.264 CRF16, AAC 192k, -14 LUFS.",
    "FIX: drift>raise ref/lower motion; swap>restate anchors+negative; flicker>lower CFG; lips>re-time lines.",
]

FORMULA = "\n".join(LINES)


def main() -> None:
    if not 1 <= len(FORMULA) <= 1000 or not FORMULA.strip():
        raise SystemExit(f"gate failed: {len(FORMULA)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
