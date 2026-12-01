import os
from pathlib import Path


ENTRY = (
    "Rent a bike by the minute on Solana and pay by the second — "
    "the meter stops when you do, for fractions of a cent."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
