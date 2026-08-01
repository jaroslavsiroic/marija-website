#!/usr/bin/env python3
"""Generate heart PWA icons with no external dependencies (stdlib zlib only).

Draws an implicit heart curve  (x^2 + y^2 - 1)^3 - x^2 * y^3 < 0  onto a soft
pink full-bleed background (safe for maskable icons), with 3x3 supersampled
anti-aliasing. Outputs RGBA PNGs into ../icons/.
"""
import os, struct, zlib, math

OUT = os.path.join(os.path.dirname(__file__), "..", "icons")
os.makedirs(OUT, exist_ok=True)

# Colours (R, G, B)
BG_TOP    = (0xFF, 0xE3, 0xEE)   # soft pink, top of vertical gradient
BG_BOT    = (0xFF, 0xC2, 0xDA)   # deeper pink, bottom
HEART_TOP = (0xFF, 0x6F, 0x9C)   # heart gradient top
HEART_BOT = (0xE2, 0x3E, 0x6D)   # heart gradient bottom (deep rose)

def heart_inside(X, Y):
    a = X * X + Y * Y - 1.0
    return a * a * a - X * X * Y * Y * Y < 0.0

# Find the heart's bounding box in curve space so we can centre + fit it.
def heart_bbox(n=600):
    xs, ys = [], []
    for i in range(n):
        X = -2.0 + 4.0 * i / (n - 1)
        for j in range(n):
            Y = -2.0 + 4.0 * j / (n - 1)
            if heart_inside(X, Y):
                xs.append(X); ys.append(Y)
    return min(xs), max(xs), min(ys), max(ys)

XMIN, XMAX, YMIN, YMAX = heart_bbox()
XC = (XMIN + XMAX) / 2.0
YC = (YMIN + YMAX) / 2.0
SPAN = max(XMAX - XMIN, YMAX - YMIN)

def lerp(a, b, t):
    return tuple(round(a[k] + (b[k] - a[k]) * t) for k in range(3))

def make_png(size, fill=0.68, ss=3):
    """fill = fraction of canvas the heart occupies. ss = supersampling factor."""
    scale = fill * size / SPAN
    row = bytearray()
    raw = bytearray()
    for py in range(size):
        raw.append(0)  # PNG filter byte (none) per scanline
        for px in range(size):
            r = g = b = 0
            for sy in range(ss):
                for sx in range(ss):
                    fx = px + (sx + 0.5) / ss
                    fy = py + (sy + 0.5) / ss
                    X = XC + (fx - size / 2.0) / scale
                    Y = YC - (fy - size / 2.0) / scale   # flip y (screen down = -Y)
                    ty = fy / size
                    if heart_inside(X, Y):
                        c = lerp(HEART_TOP, HEART_BOT, ty)
                    else:
                        c = lerp(BG_TOP, BG_BOT, ty)
                    r += c[0]; g += c[1]; b += c[2]
            n = ss * ss
            raw += bytes((r // n, g // n, b // n, 255))
    return _encode_png(size, size, bytes(raw))

def _encode_png(w, h, raw):
    def chunk(tag, data):
        c = tag + data
        return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c) & 0xffffffff)
    sig = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)  # 8-bit RGBA
    idat = zlib.compress(raw, 9)
    return sig + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")

targets = [
    ("icon-192.png", 192, 0.70),
    ("icon-512.png", 512, 0.70),
    ("icon-maskable-512.png", 512, 0.62),  # smaller heart, more padding for mask safe-zone
    ("apple-touch-icon.png", 180, 0.72),
    ("favicon-32.png", 32, 0.80),
    ("favicon-16.png", 16, 0.82),
]
for name, size, fill in targets:
    png = make_png(size, fill=fill, ss=3 if size <= 192 else 2)
    with open(os.path.join(OUT, name), "wb") as f:
        f.write(png)
    print(f"wrote {name} ({size}x{size})")
print("done")
