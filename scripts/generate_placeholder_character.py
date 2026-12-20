#!/usr/bin/env python3
"""Generate the original placeholder character PNG used by the Passport UI.

The image is drawn from simple geometric shapes. It is not derived from any
film, television, or third-party character artwork. Replace
main/assets/character/character.png to use a different picture; keep a PNG
with a transparent background, ideally 128x128.
"""

from __future__ import annotations

import argparse
import struct
import zlib
from pathlib import Path


WIDTH = 128
HEIGHT = 128


def _chunk(tag: bytes, data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)


def write_png(path: Path, pixels: list[tuple[int, int, int, int]], width: int, height: int) -> None:
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        for x in range(width):
            raw.extend(pixels[y * width + x])
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr) + _chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + _chunk(b"IEND", b"")
    path.write_bytes(png)


def _set(pixels: list[tuple[int, int, int, int]], x: int, y: int, color: tuple[int, int, int, int]) -> None:
    if 0 <= x < WIDTH and 0 <= y < HEIGHT:
        pixels[y * WIDTH + x] = color


def _fill_circle(pixels, cx: int, cy: int, radius: int, color: tuple[int, int, int, int]) -> None:
    r2 = radius * radius
    for y in range(cy - radius, cy + radius + 1):
        for x in range(cx - radius, cx + radius + 1):
            if (x - cx) * (x - cx) + (y - cy) * (y - cy) <= r2:
                _set(pixels, x, y, color)


def _fill_ellipse(pixels, cx: int, cy: int, rx: int, ry: int, color: tuple[int, int, int, int]) -> None:
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if rx == 0 or ry == 0:
                continue
            if ((x - cx) * (x - cx)) / (rx * rx) + ((y - cy) * (y - cy)) / (ry * ry) <= 1.0:
                _set(pixels, x, y, color)


def draw_placeholder() -> list[tuple[int, int, int, int]]:
    pixels = [(0, 0, 0, 0)] * (WIDTH * HEIGHT)
    body = (46, 140, 138, 255)
    body_dark = (28, 96, 98, 255)
    face = (232, 244, 236, 255)
    ink = (28, 42, 48, 255)
    blush = (232, 140, 128, 255)
    accent = (242, 184, 75, 255)

    # Soft shadow under the figure.
    _fill_ellipse(pixels, 64, 114, 34, 8, (20, 40, 44, 70))
    # Rounded body and head of an original study-buddy figure.
    _fill_ellipse(pixels, 64, 86, 30, 26, body_dark)
    _fill_ellipse(pixels, 64, 82, 28, 24, body)
    _fill_circle(pixels, 64, 50, 32, body_dark)
    _fill_circle(pixels, 64, 48, 30, body)
    _fill_ellipse(pixels, 64, 54, 20, 18, face)
    # Eyes, pupils, and a small smile.
    _fill_circle(pixels, 54, 50, 6, (255, 255, 255, 255))
    _fill_circle(pixels, 74, 50, 6, (255, 255, 255, 255))
    _fill_circle(pixels, 55, 51, 3, ink)
    _fill_circle(pixels, 75, 51, 3, ink)
    _fill_circle(pixels, 56, 50, 1, (255, 255, 255, 255))
    _fill_circle(pixels, 76, 50, 1, (255, 255, 255, 255))
    _fill_ellipse(pixels, 48, 60, 4, 2, blush)
    _fill_ellipse(pixels, 80, 60, 4, 2, blush)
    for x, y in ((58, 64), (61, 66), (64, 67), (67, 66), (70, 64)):
        _fill_circle(pixels, x, y, 1, ink)
    # Short antenna with a diamond tip, unique to this placeholder.
    for y in range(12, 22):
        _set(pixels, 64, y, body_dark)
        _set(pixels, 63, y, body)
        _set(pixels, 65, y, body)
    _fill_circle(pixels, 64, 10, 5, accent)
    # Simple feet.
    _fill_ellipse(pixels, 52, 108, 10, 5, body_dark)
    _fill_ellipse(pixels, 76, 108, 10, 5, body_dark)
    return pixels


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=str(Path(__file__).resolve().parents[1] / "main" / "assets" / "character" / "character.png"),
        help="Destination PNG path",
    )
    args = parser.parse_args()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    write_png(output, draw_placeholder(), WIDTH, HEIGHT)
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
