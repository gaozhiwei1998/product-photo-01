"""Entry for make.fun: The Product Photo Prompt Formula.

Writes formula plus example to /output/entry.txt (gate: 780).

Why this entry: a reusable formula needs named slots, not vibes,
so every bracket is a decision the seller actually makes — angle,
surface, background, light, one scale prop. The filled example
proves the slots work on a real object, a ceramic mug, without
changing a single structural word. The negatives matter as much
as the positives: no text, no hands, true colour, square crop is
what separates a hero shot from a generated poster.
"""
import os

LINE = "FORMULA: \"Studio product photo of [PRODUCT], [ANGLE: three-quarter / top-down / macro], on [SURFACE: matte stone / linen / acrylic], [BACKGROUND: seamless pastel / soft gradient], [LIGHT: large softbox left, white bounce right, gentle shadow], [PROPS: one scale cue only], ultra-sharp, true colour, no text, no hands, square crop, e-commerce hero shot.\" EXAMPLE: \"Studio product photo of a handmade ceramic mug, three-quarter angle, on matte stone, seamless warm-grey background, large softbox left with white bounce right and a gentle shadow, one linen napkin as scale cue, ultra-sharp, true colour, no text, no hands, square crop, e-commerce hero shot.\""
# Gate from the competition rules: entry.txt, 1-780 characters.
GATE = 780


def write_entry(line, out_dir):
    """Check the 780 gate and write the formula out."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 780-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
