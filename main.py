"""One funny line about daily life with AI assistants."""

import os

LINE = (
    "Living with AI assistants means I now say 'per my last prompt' "
    "to a toaster that has never once replied, and I wait anyway."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
