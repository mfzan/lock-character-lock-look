"""Write the locked-character AI video formula to entry.txt."""
import os

ENTRY = """LOCK THE CHARACTER — drift-budget formula
1 Bible: original character, 9-view sheet (front/3-4/profile, 3 expressions, hands). Lock 7 anchors: face, hair shape/colour, outfit, 3-hex palette, head:body, prop, skin tone.
2 Prompt=[anchors verbatim]+[action]+[lens/angle]+[light]+[bg]; vary last 4 only. Negative: new person, outfit change, extra fingers.
3 Continuity: seed=base+shot#, ref weight .8, LoRA .7 (20 crops); reuse wardrobe/bg plates; prev last frame=next first; cut on motion.
4 Voice first: 1 locked voice, 2.2 words/s, <=12 words/line, .3s pauses; lip-sync to waveform, mouth shut on M/B/P; ambience -24dB, music -18dB, SFX on action.
5 DRIFT BUDGET: score 7 anchors/shot vs sheet; 6+ pass, 5=inpaint/regen it, <=4 reject, never fix in edit. Check flicker/hands/text at 200%.
6 Finish: upscale 1080x1920, 24fps, denoise, grade to shot 1, H.264 CRF18, -14 LUFS. Archive bible+seeds+prompts=kit.
Fixes: face drift>ref +.05; outfit morph>freeze wardrobe; lip lag>audio +-2 frames."""


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is 1-1000")
    if "DRIFT BUDGET" not in ENTRY or ENTRY.count("\n") != 7:
        raise ValueError("entry lost its drift-budget gate or a numbered step")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
