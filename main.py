import os
import sys

ENTRY = (
    "Sorry, Maya: your 4.2GB file reached 99% at 11:58, so I clocked out early; "
    "the last 42MB is above my $40-a-month pay grade."
)


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
