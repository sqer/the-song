"""Generate crisp 192x192 and 512x512 PNG PWA icons for The Song using stdlib only."""
import struct
import zlib
from pathlib import Path


def write_png(path: Path, width: int, height: int, rgba_rows: list[bytes]):
    def chunk(chunk_type: bytes, data: bytes) -> bytes:
        c = chunk_type + data
        return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c) & 0xFFFFFFFF)

    raw = b"".join(b"\x00" + row for row in rgba_rows)
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )
    path.write_bytes(png)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * max(0.0, min(1.0, t))


def inside_rounded_rect(px: int, py: int, x0: int, y0: int, x1: int, y1: int, rad: int) -> bool:
    if px < x0 or px >= x1 or py < y0 or py >= y1:
        return False
    cx = max(x0 + rad, min(px, x1 - 1 - rad))
    cy = max(y0 + rad, min(py, y1 - 1 - rad))
    dx = px - cx
    dy = py - cy
    return dx * dx + dy * dy <= rad * rad


def render_icon(size: int, maskable: bool = False) -> list[bytes]:
    rows: list[bytes] = []
    pad = int(size * (0.21 if maskable else 0.15))
    inner_w = size - 2 * pad
    inner_h = size - 2 * pad
    # 5 neon equalizer bars centered vertically with musical rhythm heights
    heights = [0.46, 0.78, 0.96, 0.68, 0.42]
    colors = ["cyan", "cyan", "amber", "amber", "cyan"]
    gap = max(4, int(inner_w * 0.065))
    bar_w = (inner_w - 4 * gap) // 5
    rad = max(3, bar_w // 2)

    bars = []
    for i, (h_frac, kind) in enumerate(zip(heights, colors)):
        x0 = pad + i * (bar_w + gap)
        x1 = x0 + bar_w
        bh = int(inner_h * h_frac)
        y1 = size - pad
        y0 = y1 - bh
        bars.append((x0, y0, x1, y1, kind))

    outer_r = 0 if maskable else int(size * 0.19)

    for y in range(size):
        row = bytearray(size * 4)
        ty = y / max(1, size - 1)
        for x in range(size):
            tx = x / max(1, size - 1)
            if outer_r > 0 and not inside_rounded_rect(x, y, 0, 0, size, size, outer_r):
                continue

            # Dark studio gradient background
            r_col = int(lerp(15, 6, (tx + ty) * 0.5))
            g_col = int(lerp(24, 10, (tx + ty) * 0.5))
            b_col = int(lerp(48, 22, (tx + ty) * 0.5))

            for x0, y0, x1, y1, kind in bars:
                if inside_rounded_rect(x, y, x0, y0, x1, y1, rad):
                    bt = (y - y0) / max(1, y1 - y0)
                    if kind == "amber":
                        r_col = int(lerp(251, 249, bt))
                        g_col = int(lerp(191, 115, bt))
                        b_col = int(lerp(36, 22, bt))
                    else:
                        r_col = int(lerp(56, 99, bt))
                        g_col = int(lerp(189, 102, bt))
                        b_col = int(lerp(248, 241, bt))
                    break

            off = x * 4
            row[off] = r_col
            row[off + 1] = g_col
            row[off + 2] = b_col
            row[off + 3] = 255
        rows.append(bytes(row))
    return rows


def main():
    pub = Path(__file__).resolve().parent.parent / "public"
    pub.mkdir(parents=True, exist_ok=True)
    write_png(pub / "icon-192.png", 192, 192, render_icon(192, maskable=False))
    write_png(pub / "icon-512.png", 512, 512, render_icon(512, maskable=False))
    write_png(pub / "icon-maskable-512.png", 512, 512, render_icon(512, maskable=True))
    print("Generated icon-192.png, icon-512.png, icon-maskable-512.png")


if __name__ == "__main__":
    main()
