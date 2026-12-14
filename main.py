import os

# Revised draft: v1 stacked generic complaints ("scrolled all day",
# "everything important"). This version keeps one specific, recognisable
# scene instead -- the flashlight hunt for a charger that was underneath
# the owner all along -- so the verdict lands in a single image.
ENTRY = (
    "I'm at 3% because you used my flashlight "
    "to find the charger you were sitting on."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
