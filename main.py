"""Write the entry picture: a golden retriever sitting proudly in exploded
sofa-cushion fluff, pretending it never touched the cushion.

The picture ships as assets/entry.jpg (1024x1024 JPEG, under 1 MiB);
the program copies it to /output/entry.png.
"""

import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def check_gate(path: str) -> int:
    """Fail loudly rather than ship a picture the gate would refuse:
    a whole JPEG (SOI magic and EOI marker) of at most 1 MiB."""
    size = os.path.getsize(path)
    if size == 0 or size > 1_048_576:
        raise SystemExit(f"entry picture is {size} bytes, outside the 1 MiB gate")
    with open(path, "rb") as handle:
        magic = handle.read(2)
        handle.seek(-2, os.SEEK_END)
        tail = handle.read(2)
    if magic != b"\xff\xd8" or tail != b"\xff\xd9":
        raise SystemExit("entry picture is not a whole JPEG")
    return size


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "assets", "entry.jpg")
    size = check_gate(source)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    print(f"wrote /output/entry.png ({size} bytes, whole JPEG, gate OK)")


if __name__ == "__main__":
    main()
