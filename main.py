"""One line, real laughs: life with AI assistants (<=140 chars)."""
import os

LINE = "My AI remembers every word I've said, just not why I opened the fridge. Honestly, same."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
