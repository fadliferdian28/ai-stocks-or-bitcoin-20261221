"""Write the one-line call to the make.fun output directory."""

import os

ENTRY = (
    "Bitcoin will beat AI stocks over the next 12 months: AI must grow "
    "into a price already paid for, while Bitcoin only needs liquidity "
    "to return to a supply that cannot grow."
)


def check_gate(text: str) -> str:
    """Fail loudly rather than ship a line the gate would refuse."""
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} characters, gate is 180")
    if not text.strip():
        raise ValueError("entry is only white space")
    return text


def main() -> None:
    entry = check_gate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")


if __name__ == "__main__":
    main()
