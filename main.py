import os

ENTRY = (
    "Template: [color+material+product], hero shot centered, filling 80% of frame, "
    "seamless matte [white] cyclorama, soft contact shadow, camera 45° three-quarter "
    "at mid-height, 85mm f/8 ISO100, large softbox 45° upper-left, 1m away, 5500K "
    "diffused daylight, white bounce card right, rim light behind, clean "
    "e-commerce style, true color, tack-sharp label, one product only, "
    "no props/hands/text. "
    "Swap only brackets.\n"
    "Example: matte sage ceramic mug, hero shot centered, filling 80% of frame, "
    "seamless matte white cyclorama, soft contact shadow, camera 45° three-quarter "
    "at mug mid-height, 85mm f/8 ISO100, large softbox 45° upper-left, 1m away, "
    "5500K diffused daylight, white bounce card right, faint rim light behind, "
    "e-commerce, true color, tack-sharp glaze, no props/hands/text."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
