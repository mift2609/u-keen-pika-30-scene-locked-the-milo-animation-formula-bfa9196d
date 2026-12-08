"""Scene-Locked: The Milo Animation Formula entry writer (stdlib only)."""
import os

ENTRY = (
    "MILO LOCK. SHEET (verbatim): 'Milo, small round orange "
    "tabby, cream muzzle/chest/paws, 3 forehead stripes, green eyes, white "
    "tail tip, red collar, brass bell; 2D painterly, ink outlines, "
    "teal-amber palette, rain-gloss reflections.' 4 ref stills+lantern sheet, "
    "character weight 0.85, seed 4217 locked. TEMPLATE: "
    "[sheet]+[one-verb action]+[lens/move]+'no text/extra animals'. "
    "WORKFLOW: storyboard stills, approve, image-to-video 5s, 24fps, motion "
    "0.45, CFG 6.5, denoise 0.55; last frame of scene N = first-frame ref of "
    "N+1; upscale 2x, grain 0.12. "
    "SOUND: rain bed -18dB throughout, lantern hum 220Hz, bell tick on cuts, "
    "4-note piano motif, no dialogue. SCENES: 1 rainy street, Milo shakes "
    "off rain (24mm push-in); 2 lantern flickers in puddle (low 35mm); 3 "
    "Milo paws it, glow warms his face (50mm close); 4 "
    "chase glow down alley, bell syncs steps (tracking); 5 lantern lights, "
    "rain eases, Milo curls beside it (pull-back). QC: reject drifted "
    "stripes/collar/tail-tip; regen same seed, motion -0.1."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
