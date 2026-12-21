"""Write the one-line call to the make.fun output directory."""

import os

ENTRY = (
    "Bitcoin will beat AI stocks over the next 12 months: AI must grow "
    "into a price already paid for, while Bitcoin only needs liquidity "
    "to return to a supply that cannot grow."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
