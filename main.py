"""Vanilla-coffee room scent recipe, inside the 800-character gate."""
import os
from pathlib import Path

ENTRY = """Velvet Cafe Simmer (room scent only)
750 ml water; 18 g coarse dark coffee; 1/2 vanilla pod, split and scraped; 1 tbsp cocoa; 1 tbsp brown sugar; 2 tbsp rolled oats; 1 cinnamon stick (5 g); 2 cracked cardamom pods; 2 orange-peel strips (10 g, no pith); 0.5 g salt.
1. Toast oats, cinnamon and cardamom in a dry pan, medium-low, 90 seconds, stirring, until nutty.
2. Add the rest, bring just to a boil, then simmer uncovered on lowest heat 25 minutes. Top up with 200 ml hot water if needed; never leave unattended.
3. Rest the warm pan in the room 1 hour, then discard. Do not drink or apply to skin.
Scent: espresso softened by creamy vanilla, cocoa and praline-like oats, lifted by orange-cardamom. Half a pod and a pinch of salt keep it plush, never bitter or sugary."""

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
