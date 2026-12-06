#!/usr/bin/env python3
"""Today's News in One Image -- Monday 7 December 2026 (small-pool edition).

Pure-stdlib program: draws a 1024x1024 newspaper front page with a tiny
embedded 5x7 bitmap font and a hand-rolled PNG encoder. No Pillow, no
network, no external files. All scenes are flat illustrations drawn by
this program, never photographs and never presented as photographs.
"""
import os
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- font 5x7
# Each glyph: 7 rows of 5 cells, '#' = ink.
FONT = {
    'A': ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    'B': ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    'C': ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    'D': ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    'E': ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    'F': ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    'G': ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    'H': ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    'I': ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    'J': ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    'K': ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    'L': ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    'M': ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    'N': ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    'O': ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    'P': ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    'Q': ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    'R': ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    'S': ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    'T': ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    'U': ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    'V': ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    'W': ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    'X': ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    'Y': ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    'Z': ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    'a': ("00000", "00000", "01110", "00001", "01111", "10001", "01111"),
    'b': ("10000", "10000", "11110", "10001", "10001", "10001", "11110"),
    'c': ("00000", "00000", "01110", "10001", "10000", "10001", "01110"),
    'd': ("00001", "00001", "01111", "10001", "10001", "10001", "01111"),
    'e': ("00000", "00000", "01110", "10001", "11111", "10000", "01110"),
    'f': ("00110", "01001", "01000", "11110", "01000", "01000", "01000"),
    'g': ("00000", "01111", "10001", "10001", "01111", "00001", "01110"),
    'h': ("10000", "10000", "11110", "10001", "10001", "10001", "10001"),
    'i': ("00100", "00000", "01100", "00100", "00100", "00100", "01110"),
    'j': ("00010", "00000", "00110", "00010", "00010", "00010", "01100"),
    'k': ("10000", "10000", "10010", "10100", "11000", "10100", "10010"),
    'l': ("01100", "00100", "00100", "00100", "00100", "00100", "01110"),
    'm': ("00000", "00000", "11010", "10101", "10101", "10101", "10101"),
    'n': ("00000", "00000", "11110", "10001", "10001", "10001", "10001"),
    'o': ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
    'p': ("00000", "11110", "10001", "10001", "11110", "10000", "10000"),
    'q': ("00000", "00000", "01111", "10001", "10001", "01111", "00001"),
    'r': ("00000", "00000", "10110", "11001", "10000", "10000", "10000"),
    's': ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
    't': ("01000", "01000", "11100", "01000", "01000", "01001", "00110"),
    'u': ("00000", "00000", "10001", "10001", "10001", "10011", "01101"),
    'v': ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
    'w': ("00000", "00000", "10001", "10101", "10101", "10101", "01010"),
    'x': ("00000", "00000", "10001", "01010", "00100", "01010", "10001"),
    'y': ("00000", "00000", "10001", "10001", "01111", "00001", "01110"),
    'z': ("00000", "00000", "11111", "00010", "00100", "01000", "11111"),
    '0': ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    '1': ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    '2': ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    '3': ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    '4': ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    '5': ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    '6': ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    '7': ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    '8': ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    '9': ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    ' ': ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    '.': ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ',': ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ':': ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ';': ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    '!': ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    '?': ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "01010", "00000", "00000", "00000", "00000"),
    '-': ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
    '(': ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ')': ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    '/': ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    '%': ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    '&': ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    '+': ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    '=': ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    '*': ("00000", "10101", "01110", "11111", "01110", "10101", "00000"),
    '|': ("00100", "00100", "00100", "00100", "00100", "00100", "00100"),
}

# ---------------------------------------------------------------- canvas
PAPER = (247, 242, 231)
INK = (22, 22, 22)
NAVY = (22, 38, 79)
RED = (163, 22, 33)
GOLD = (176, 141, 60)
GREY = (90, 86, 78)
RULE = (60, 54, 44)


class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(c)

    def rect(self, x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, c)

    def hline(self, x, y, w, c):
        self.rect(x, y, w, 1, c)

    def vline(self, x, y, h, c):
        self.rect(x, y, 1, h, c)

    def line(self, x0, y0, x1, y1, c):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.set(xx, yy, c)

    def disc_outline(self, cx, cy, r, c):
        for a in range(360):
            import math
            x = int(cx + r * math.cos(math.radians(a)))
            y = int(cy + r * math.sin(math.radians(a)))
            self.set(x, y, c)

    def half_disc_top(self, cx, cy, r, c):
        # upper half-disc only: arch top, never spills below cy
        for yy in range(cy - r, cy + 1):
            dx = int((r * r - (yy - cy) ** 2) ** 0.5)
            for xx in range(cx - dx, cx + dx + 1):
                self.set(xx, yy, c)

    def tri(self, x0, y0, x1, y1, x2, y2, c):
        ymin = min(y0, y1, y2)
        ymax = max(y0, y1, y2)
        for yy in range(ymin, ymax + 1):
            xs = []
            for (ax, ay, bx, by) in ((x0, y0, x1, y1), (x1, y1, x2, y2),
                                    (x2, y2, x0, y0)):
                if ay == by:
                    continue
                if min(ay, by) <= yy < max(ay, by):
                    xs.append(ax + (yy - ay) * (bx - ax) / (by - ay))
            if len(xs) >= 2:
                for xx in range(int(min(xs)), int(max(xs)) + 1):
                    self.set(xx, yy, c)

    # -- text -----------------------------------------------------------
    def text_w(self, s, scale):
        return len(s) * 6 * scale - scale

    def draw_text(self, x, y, s, scale, c):
        cx = x
        for ch in s:
            g = FONT.get(ch, FONT[' '])
            for r in range(7):
                row = g[r]
                for col in range(5):
                    if row[col] == '1':
                        self.rect(cx + col * scale, y + r * scale,
                                  scale, scale, c)
            cx += 6 * scale
        return cx

    def text_center(self, x, y, w, s, scale, c):
        tw = self.text_w(s, scale)
        self.draw_text(x + max(0, (w - tw) // 2), y, s, scale, c)

    def wrap(self, s, scale, max_w):
        max_chars = max(1, max_w // (6 * scale))
        words = s.split(' ')
        lines, cur = [], ''
        for wd in words:
            trial = (cur + ' ' + wd).strip()
            if len(trial) <= max_chars:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = wd
        if cur:
            lines.append(cur)
        return lines

    def para(self, x, y, s, scale, max_w, c, leading=None):
        lh = leading if leading is not None else 7 * scale + 3
        yy = y
        for ln in self.wrap(s, scale, max_w):
            self.draw_text(x, yy, ln, scale, c)
            yy += lh
        return yy


def save_png(cv, path):
    def chunk(tag, data):
        out = struct.pack('>I', len(data)) + tag + data
        out += struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
        return out

    raw = bytearray()
    for y in range(cv.h):
        raw.append(0)
        raw.extend(cv.px[y * cv.w * 3:(y + 1) * cv.w * 3])
    data = b'\x89PNG\r\n\x1a\n'
    data += chunk(b'IHDR', struct.pack('>IIBBBBB', cv.w, cv.h, 8, 2, 0, 0, 0))
    data += chunk(b'IDAT', zlib.compress(bytes(raw), 9))
    data += chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(data)
    os.chmod(path, 0o644)

# ---------------------------------------------------------------- scenes
# Every scene is a flat illustration drawn by this program. No photos,
# no downloaded images, nothing presented as a photograph.

def scene_doha(cv, x, y, w, h):
    """Doha skyline at dusk: towers, flags, conference table."""
    sky = (232, 196, 138)
    cv.rect(x, y, w, h, sky)
    cv.circle(x + int(w * 0.78), y + int(h * 0.24), 16, (240, 214, 150))
    cv.rect(x, y + int(h * 0.62), w, h - int(h * 0.62), (46, 92, 122))
    # towers
    cv.rect(x + 12, y + 30, 34, h - 30, NAVY)
    cv.rect(x + 54, y + 12, 30, h - 12, (38, 58, 110))
    cv.tri(x + 54, y + 12, x + 84, y + 12, x + 69, y - 2, (38, 58, 110))
    cv.rect(x + 92, y + 44, 26, h - 44, NAVY)
    cv.circle(x + 105, y + 38, 7, GOLD)
    cv.rect(x + 126, y + 20, 30, h - 20, (38, 58, 110))
    cv.rect(x + 164, y + 48, 34, h - 48, NAVY)
    # windows
    for wx in range(x + 18, x + 44, 9):
        for wy in range(y + 38, y + h - 14, 12):
            cv.rect(wx, wy, 4, 6, (240, 214, 150))
    for wx in range(x + 60, x + 82, 9):
        for wy in range(y + 22, y + h - 14, 12):
            cv.rect(wx, wy, 4, 6, (240, 214, 150))
    # flag poles with small flags
    for fx, fc in ((x + 210, RED), (x + 238, (255, 255, 255)),
                   (x + 266, (0, 122, 61))):
        cv.vline(fx, y + 34, h - 80, INK)
        cv.rect(fx + 1, y + 34, 20, 12, fc)
    # conference table + delegates (silhouettes)
    cv.rect(x + 200, y + h - 46, 130, 10, (90, 60, 30))
    for dx in range(0, 121, 30):
        cv.circle(x + 212 + dx, y + h - 58, 8, INK)
        cv.rect(x + 204 + dx, y + h - 50, 16, 6, INK)
    cv.rect(x, y, w, 3, GOLD)
    cv.rect(x, y + h - 3, w, 3, GOLD)


def scene_reko(cv, x, y, w, h):
    """Balochistan desert: hills, mine headframe, harsh sun."""
    cv.rect(x, y, w, h, (238, 214, 170))
    cv.circle(x + int(w * 0.8), y + 22, 15, (232, 160, 60))
    cv.tri(x, y + h, x + 90, y + 26, x + 180, y + h, (198, 158, 104))
    cv.tri(x + 120, y + h, x + 220, y + 40, x + 320, y + h, (176, 134, 84))
    cv.rect(x, y + int(h * 0.72), w, h - int(h * 0.72), (146, 104, 62))
    # mine headframe
    bx, by = x + 52, y + 34
    cv.line(bx, by + 78, bx + 18, by, INK)
    cv.line(bx + 36, by + 78, bx + 18, by, INK)
    cv.line(bx, by + 78, bx + 36, by + 78, INK)
    cv.line(bx + 6, by + 52, bx + 30, by + 52, INK)
    cv.line(bx + 9, by + 26, bx + 27, by + 26, INK)
    cv.rect(bx + 12, by - 8, 12, 10, INK)
    cv.line(bx + 18, by - 8, bx + 58, by - 26, INK)
    # conveyor + spoil heaps
    cv.line(x + 120, y + h - 30, x + 300, y + h - 62, (90, 66, 40))
    cv.tri(x + 250, y + h, x + 285, y + h - 34, x + 320, y + h, (120, 88, 52))
    cv.tri(x + 300, y + h, x + 330, y + h - 22, x + 360, y + h, (120, 88, 52))
    cv.rect(x, y, w, 3, GOLD)
    cv.rect(x, y + h - 3, w, 3, GOLD)


def scene_tunnel(cv, x, y, w, h):
    """Expressway tunnel at night: arch, bus, smoke, glow."""
    cv.rect(x, y, w, h, (58, 60, 66))
    cx = x + w // 2
    # tunnel portal: dark opening with stepped arch top (stays in-scene)
    cv.rect(cx - 100, y + 16, 200, h - 16, (12, 13, 18))
    cv.rect(cx - 60, y + 8, 120, 8, (12, 13, 18))
    cv.rect(cx - 80, y + 12, 160, 4, (12, 13, 18))
    # road
    cv.rect(x, y + h - 22, w, 22, (44, 46, 52))
    for rx in range(x + 8, x + w - 8, 34):
        cv.rect(rx, y + h - 12, 18, 3, (220, 190, 90))
    # truck cab + trailer in front of the portal
    cv.rect(cx - 92, y + h - 56, 52, 24, (120, 40, 28))
    cv.rect(cx - 40, y + h - 50, 20, 18, (90, 32, 22))
    cv.circle(cx - 78, y + h - 30, 6, INK)
    cv.circle(cx - 50, y + h - 30, 6, INK)
    # bus behind
    cv.rect(cx + 8, y + h - 60, 62, 28, (200, 170, 60))
    for wx in range(cx + 14, cx + 66, 12):
        cv.rect(wx, y + h - 54, 8, 10, (180, 220, 240))
    cv.circle(cx + 20, y + h - 30, 6, INK)
    cv.circle(cx + 58, y + h - 30, 6, INK)
    # flames + smoke rising from the truck
    cv.tri(cx - 86, y + h - 56, cx - 64, y + h - 56, cx - 75, y + h - 76,
           (240, 140, 40))
    cv.tri(cx - 74, y + h - 56, cx - 56, y + h - 56, cx - 65, y + h - 74,
           (240, 190, 60))
    cv.circle(cx - 72, y + 18, 5, (150, 150, 150))
    cv.circle(cx - 58, y + 12, 4, (170, 170, 170))
    # warning lights
    cv.circle(x + 16, y + 14, 5, RED)
    cv.circle(x + w - 16, y + 14, 5, RED)
    cv.rect(x, y, w, 3, GOLD)
    cv.rect(x, y + h - 3, w, 3, GOLD)


def scene_azores(cv, x, y, w, h):
    """Sao Miguel: green slopes, white houses, flood water, rain."""
    cv.rect(x, y, w, h, (168, 200, 220))
    cv.tri(x, y + h, x + 110, y + 18, x + 230, y + h, (74, 140, 82))
    cv.tri(x + 160, y + h, x + 300, y + 30, x + 430, y + h, (56, 120, 70))
    cv.circle(x + 40, y + 18, 14, (240, 240, 220))
    # white houses with red roofs
    for hx, hy in ((x + 30, y + h - 78), (x + 92, y + h - 70),
                   (x + 300, y + h - 76), (x + 356, y + h - 68)):
        cv.rect(hx, hy, 44, 30, (245, 245, 240))
        cv.tri(hx - 3, hy, hx + 22, hy - 14, hx + 47, hy, (178, 60, 44))
        cv.rect(hx + 18, hy + 14, 8, 16, (90, 60, 40))
    # flood water
    cv.rect(x, y + h - 48, w, 48, (96, 120, 150))
    cv.rect(x, y + h - 48, w, 4, (150, 180, 210))
    for wx in range(x + 10, x + w - 10, 46):
        cv.hline(wx, y + h - 34, 26, (190, 210, 235))
        cv.hline(wx + 12, y + h - 20, 22, (190, 210, 235))
    # drifting car in the water
    cv.rect(x + 180, y + h - 44, 46, 12, (200, 60, 50))
    cv.rect(x + 192, y + h - 52, 22, 9, (200, 60, 50))
    # rain streaks
    for rx in range(x + 8, x + w - 8, 30):
        cv.line(rx, y + 8, rx - 6, y + 26, (220, 230, 240))
        cv.line(rx + 14, y + 44, rx + 8, y + 62, (220, 230, 240))
    cv.rect(x, y, w, 3, GOLD)
    cv.rect(x, y + h - 3, w, 3, GOLD)


def scene_mi5(cv, x, y, w, h):
    """London at night: clock tower, skyline, shield."""
    cv.rect(x, y, w, h, (30, 38, 66))
    cv.circle(x + int(w * 0.82), y + 20, 13, (230, 220, 180))
    # skyline
    for bx, bh in ((x + 8, 46), (x + 44, 62), (x + 250, 52), (x + 286, 70),
                   (x + 322, 44)):
        cv.rect(bx, y + h - bh, 30, bh, (16, 22, 44))
    # clock tower
    cv.rect(x + 120, y + 18, 34, h - 18, (52, 60, 96))
    cv.tri(x + 120, y + 18, x + 154, y + 18, x + 137, y + 2, (52, 60, 96))
    cv.circle(x + 137, y + 44, 12, (240, 236, 210))
    cv.line(x + 137, y + 44, x + 137, y + 36, INK)
    cv.line(x + 137, y + 44, x + 144, y + 46, INK)
    # shield emblem
    sx, sy = x + 210, y + 30
    cv.tri(sx, sy + 34, sx + 18, sy + 42, sx + 36, sy + 34, (176, 141, 60))
    cv.rect(sx, sy, 36, 36, (176, 141, 60))
    cv.tri(sx, sy + 34, sx + 18, sy + 52, sx + 36, sy + 34, (176, 141, 60))
    cv.draw_text(sx + 13, sy + 12, "!", 2, NAVY)
    # lit windows
    for wx in range(x + 126, x + 150, 9):
        for wy in range(y + 62, y + h - 10, 14):
            cv.rect(wx, wy, 4, 6, (240, 214, 150))
    cv.rect(x, y, w, 3, GOLD)
    cv.rect(x, y + h - 3, w, 3, GOLD)


# ---------------------------------------------------------------- layout
def card_border(cv, x, y, w, h):
    cv.rect(x, y, w, h, PAPER)
    cv.rect(x, y, w, 2, RULE)
    cv.rect(x, y + h - 2, w, 2, RULE)
    cv.rect(x, y, 2, h, RULE)
    cv.rect(x + w - 2, y, 2, h, RULE)


def small_card(cv, x, y, w, h, scene, kicker, headline, body, source,
               date_label, background=False):
    card_border(cv, x, y, w, h)
    ih = 84
    scene(cv, x + 8, y + 8, w - 16, ih)
    ty = y + 8 + ih + 10
    tx = x + 14
    tw = w - 28
    cv.draw_text(tx, ty, kicker, 2, RED)
    # date badge, right-aligned on the kicker line
    dw = cv.text_w(date_label, 2)
    cv.rect(x + w - 14 - dw - 10, ty - 3, dw + 10, 18, NAVY)
    cv.draw_text(x + w - 14 - dw - 5, ty, date_label, 2, (255, 255, 255))
    ty += 22
    ty = cv.para(tx, ty, headline, 3, tw, INK, leading=22)
    ty += 4
    ty = cv.para(tx, ty, body, 2, tw, (40, 38, 34), leading=16)
    ty += 6
    cv.draw_text(tx, ty, source, 2, GREY)


def build():
    cv = Canvas(W, H, PAPER)
    # outer frame
    cv.rect(0, 0, W, 4, INK)
    cv.rect(0, H - 4, W, 4, INK)
    cv.rect(0, 0, 4, H, INK)
    cv.rect(W - 4, 0, 4, H, INK)

    # masthead
    cv.rect(10, 10, W - 20, 106, NAVY)
    cv.rect(10, 10, W - 20, 3, GOLD)
    cv.rect(10, 113, W - 20, 3, GOLD)
    cv.text_center(10, 24, W - 20, "THE WORLD IN ONE PAGE", 5, (255, 255, 255))
    cv.text_center(10, 70, W - 20, "MONDAY 7 DECEMBER 2026", 3,
                   (240, 214, 150))
    cv.text_center(10, 96, W - 20, "FIVE STORIES  |  FIVE REGIONS  |  EVERY STORY DATED",
                   2, (200, 205, 220))

    # standfirst strip
    cv.para(24, 128, "The weekend's biggest stories, carrying into Monday.", 2,
            W - 48, (60, 54, 44), leading=17)
    cv.hline(14, 152, W - 28, RULE)

    # ---- lead story: Doha Forum --------------------------------------
    lx, ly, lw, lh = 14, 160, W - 28, 280
    card_border(cv, lx, ly, lw, lh)
    scene_doha(cv, lx + 10, ly + 10, 380, lh - 20)
    tx = lx + 410
    tw = lw - 430
    ty = ly + 16
    cv.draw_text(tx, ty, "LEAD STORY - DIPLOMACY", 2, RED)
    dw = cv.text_w("5-7 DEC 2026", 2)
    cv.rect(lx + lw - 16 - dw - 10, ty - 3, dw + 10, 18, NAVY)
    cv.draw_text(lx + lw - 16 - dw - 5, ty, "5-7 DEC 2026", 2,
                 (255, 255, 255))
    ty += 24
    ty = cv.para(tx, ty, "DOHA FORUM: NO EXIT IN SIGHT AS US-IRAN STANDOFF DRAGS ON",
                 3, tw, INK, leading=24)
    ty += 6
    ty = cv.para(tx, ty, "Leaders from 126 countries met in Doha on 5-6 Dec as "
                 "Qatar tried to revive US-Iran talks. UN chief Guterres "
                 "condemned Israel's Gaza strikes, while Trump said the US "
                 "seeks no deal with Iran now.", 2, tw, (40, 38, 34),
                 leading=17)
    ty += 8
    cv.draw_text(tx, ty, "Sources: AP, 5 Dec 2026; Timesng, Dec 2026", 2, GREY)
    cv.draw_text(tx, ty + 18, "Workshops continue into Monday 7 Dec.", 2, GREY)

    # ---- row 2 --------------------------------------------------------
    y2 = 448
    h2 = 268
    small_card(cv, 14, y2, 490, h2, scene_reko, "PAKISTAN - MINING",
               "MINE SIEGE ENDS: 9 DEAD AS BARRICK HALTS REKO DIQ",
               "Militants stormed Barrick's Reko Diq camp in Balochistan "
               "on 5 Dec and seized hostages. Nine died, including one "
               "Australian and two South Africans.",
               "Sources: Reuters, CNN, 5-6 Dec 2026",
               "5-6 DEC 2026")
    small_card(cv, 520, y2, 490, h2, scene_tunnel, "CHINA - DISASTER",
               "TUNNEL FIRE IN FUJIAN KILLS 26",
               "A truck tyre fire trapped a bus in the Jikeng Tunnel near "
               "Ningde on 5 Dec. Twenty-six died; five people were "
               "detained.",
               "Sources: CCTV/AP; CGTN, 6 Dec 2026",
               "5-6 DEC 2026")

    # ---- row 3 --------------------------------------------------------
    y3 = 724
    h3 = 260
    small_card(cv, 14, y3, 490, h3, scene_azores, "PORTUGAL - WEATHER",
               "FLASH FLOODS SWAMP SAO MIGUEL",
               "Torrential rain on 5 Dec flooded Sao Miguel in the "
               "Azores. Civil Protection counted 102 incidents and "
               "13 injured.",
               "Sources: Anadolu Agency; IPMA, 5-6 Dec",
               "5-6 DEC 2026")
    small_card(cv, 520, y3, 490, h3, scene_mi5, "BACKGROUND - 24 NOV 2026",
               "MI5 WARNS UK FIRMS OF RUSSIAN SABOTAGE RISK",
               "MI5 warned firms supplying Ukraine of Russian proxy "
               "attacks, including arson. Russia denied any attack plan.",
               "Sources: Al Jazeera; Breaking Defense",
               "24 NOV 2026", background=True)

    # footer
    cv.text_center(10, 994, W - 20,
                   "All scenes are illustrations drawn for this page, not photographs.",
                   2, GREY)
    return cv


def main():
    out = "/output/entry.png"
    os.makedirs("/output", exist_ok=True)
    cv = build()
    save_png(cv, out)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
