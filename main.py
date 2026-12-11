"""Write one 3-ingredient recipe line that tastes expensive.

Three cheap ingredients -- butter, spaghetti, parmesan -- and one
small trick: browning the butter to nutty amber and emulsifying it
with starchy pasta water off the heat, so the sauce turns silky and
toffee-rich instead of greasy.
"""

import os

ENTRY = (
    "Brown 80g butter to nutty amber, toss 200g hot spaghetti + 40g "
    "parmesan with pasta water off heat: silky, toffee-rich strands "
    "like a €30 trattoria plate."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-160 UTF-8 characters on
    # one line, so fail loudly here rather than ship an invalid entry.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, limit 160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars): {ENTRY}")


if __name__ == "__main__":
    main()
