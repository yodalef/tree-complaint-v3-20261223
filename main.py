import os
from pathlib import Path

ENTRY = (
    "For the record: you felled me, wired me to the wall, hung your "
    "grandmother's baubles on my corpse, and now, Christmas morning, "
    "you complain I'm shedding needles on your rug."
)
LIMIT = 200


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"{len(ENTRY)} > {LIMIT}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
