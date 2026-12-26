"""Write the entry picture: a golden retriever sitting proudly in exploded
sofa-cushion fluff, pretending it never touched the cushion.

The picture ships as assets/entry.jpg (1024x1024 JPEG, under 1 MiB);
the program copies it to /output/entry.png.
"""

import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024

# Start-Of-Frame markers carry the frame dimensions. 0xC4 (DHT), 0xC8
# (reserved JPG) and 0xCC (DAC) sit in the same range but are not SOF.
_SOF_MARKERS = frozenset(range(0xC0, 0xD0)) - {0xC4, 0xC8, 0xCC}
# Markers with no length-prefixed payload: TEM and RST0-RST7 (SOI/EOI are
# handled before the scan starts / ends it).
_STANDALONE_MARKERS = frozenset({0x01}) | frozenset(range(0xD0, 0xD8))


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Return (width, height) parsed from the JPEG SOF marker.

    Walks the marker segments after SOI using only the standard library,
    skipping each length-prefixed segment, until a Start-Of-Frame segment
    yields precision(1) + height(2) + width(2), big-endian.
    """
    if data[:2] != b"\xff\xd8":
        raise SystemExit("entry picture is not a JPEG (missing SOI marker)")
    pos = 2
    while pos + 1 < len(data):
        if data[pos] != 0xFF:
            raise SystemExit(f"corrupt JPEG: expected marker at byte {pos}")
        marker = data[pos + 1]
        # Skip 0xFF fill bytes that may precede a marker.
        while marker == 0xFF and pos + 2 < len(data):
            pos += 1
            marker = data[pos + 1]
        if marker == 0xD9:  # EOI before any frame header
            break
        if marker in _STANDALONE_MARKERS:
            pos += 2
            continue
        if pos + 4 > len(data):
            raise SystemExit("corrupt JPEG: truncated segment header")
        seg_len = int.from_bytes(data[pos + 2 : pos + 4], "big")
        if seg_len < 2 or pos + 2 + seg_len > len(data):
            raise SystemExit("corrupt JPEG: segment length out of bounds")
        if marker in _SOF_MARKERS:
            if seg_len < 7:
                raise SystemExit("corrupt JPEG: SOF segment too short")
            height = int.from_bytes(data[pos + 5 : pos + 7], "big")
            width = int.from_bytes(data[pos + 7 : pos + 9], "big")
            return width, height
        if marker == 0xDA:  # SOS: scan data starts, no SOF seen
            break
        pos += 2 + seg_len
    raise SystemExit("entry picture has no JPEG frame header (SOF marker)")


def check_gate(path: str) -> tuple[int, int, int]:
    """Fail loudly rather than ship a picture the gate would refuse:
    a whole JPEG (SOI magic and EOI marker) of at most 1 MiB whose SOF
    dimensions are exactly 1024x1024."""
    size = os.path.getsize(path)
    if size == 0 or size > 1_048_576:
        raise SystemExit(f"entry picture is {size} bytes, outside the 1 MiB gate")
    with open(path, "rb") as handle:
        data = handle.read()
    if data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise SystemExit("entry picture is not a whole JPEG")
    width, height = jpeg_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit(
            f"entry picture is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return size, width, height


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "assets", "entry.jpg")
    size, width, height = check_gate(source)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    print(
        f"wrote /output/entry.png ({size} bytes, whole JPEG, "
        f"{width}x{height} verified from SOF marker, gate OK)"
    )


if __name__ == "__main__":
    main()
