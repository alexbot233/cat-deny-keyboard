#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard - deterministic stdlib PNG poster."""
from __future__ import annotations

import os
import struct
import zlib

W, H = 1024, 1024
OUT_DIR = os.environ.get("OUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.png")

# Colors (R,G,B)
WALL = (244, 232, 214)
WALL2 = (236, 220, 198)
MON_FRAME = (58, 62, 72)
MON_FRAME2 = (78, 84, 96)
SCREEN = (232, 244, 236)
SCREEN2 = (214, 234, 222)
KEYBOARD_DECK = (214, 210, 202)
KEYBOARD_DECK2 = (196, 192, 184)
KEY_TOP = (246, 244, 238)
KEY_SIDE = (210, 206, 198)
KEY_PRESSED = (255, 214, 120)
KEY_PRESSED_SIDE = (230, 180, 80)
KEY_TEXT = (150, 148, 144)
CAT = (52, 54, 60)
CAT2 = (68, 70, 78)
CAT_EAR_IN = (110, 100, 108)
WHITE = (255, 255, 255)
PUPIL = (28, 30, 36)
EYE_HI = (255, 255, 255)
NOSE = (130, 112, 120)
MOUTH = (40, 40, 44)
WHISKER = (235, 235, 235)
SWEAT = (140, 200, 235)
SWEAT2 = (190, 230, 250)
GIB1 = (86, 140, 96)
GIB2 = (120, 165, 125)
GIB3 = (70, 120, 85)
SHADOW = (180, 170, 158)
PAW_PAD = (96, 92, 100)
BROW = (235, 235, 235)
ACCENT = (255, 190, 90)

# 5x7 bitmap font. Each char is 7 rows, 5 bits wide (bit 4 is leftmost).
FONT = {
    ' ': [0x00,0x00,0x00,0x00,0x00,0x00,0x00],
    'a': [0x00,0x00,0x0E,0x11,0x1F,0x11,0x11],
    'b': [0x00,0x00,0x1E,0x11,0x1E,0x11,0x1E],
    'c': [0x00,0x00,0x0E,0x11,0x10,0x11,0x0E],
    'd': [0x00,0x00,0x1E,0x11,0x11,0x11,0x1E],
    'e': [0x00,0x00,0x1F,0x10,0x1E,0x10,0x1F],
    'f': [0x00,0x00,0x1F,0x10,0x1E,0x10,0x10],
    'g': [0x00,0x00,0x0F,0x10,0x13,0x11,0x0F],
    'h': [0x00,0x00,0x11,0x11,0x1F,0x11,0x11],
    'i': [0x00,0x00,0x0E,0x04,0x04,0x04,0x0E],
    'j': [0x00,0x00,0x07,0x02,0x02,0x12,0x0C],
    'k': [0x00,0x00,0x11,0x12,0x1C,0x12,0x11],
    'l': [0x00,0x00,0x10,0x10,0x10,0x10,0x1F],
    'm': [0x00,0x00,0x11,0x1B,0x15,0x11,0x11],
    'n': [0x00,0x00,0x11,0x19,0x15,0x13,0x11],
    'o': [0x00,0x00,0x0E,0x11,0x11,0x11,0x0E],
    'p': [0x00,0x00,0x1E,0x11,0x1E,0x10,0x10],
    'q': [0x00,0x00,0x0E,0x11,0x15,0x12,0x0D],
    'r': [0x00,0x00,0x1E,0x11,0x1E,0x12,0x11],
    's': [0x00,0x00,0x0F,0x10,0x0E,0x01,0x1E],
    't': [0x00,0x00,0x1F,0x04,0x04,0x04,0x04],
    'u': [0x00,0x00,0x11,0x11,0x11,0x11,0x0E],
    'v': [0x00,0x00,0x11,0x11,0x11,0x0A,0x04],
    'w': [0x00,0x00,0x11,0x11,0x15,0x1B,0x11],
    'x': [0x00,0x00,0x11,0x0A,0x04,0x0A,0x11],
    'y': [0x00,0x00,0x11,0x0A,0x04,0x04,0x04],
    'z': [0x00,0x00,0x1F,0x02,0x04,0x08,0x1F],
    ';': [0x00,0x04,0x00,0x04,0x04,0x08,0x00],
    ':': [0x00,0x04,0x00,0x00,0x04,0x00,0x00],
    '.': [0x00,0x00,0x00,0x00,0x00,0x06,0x06],
    ',': [0x00,0x00,0x00,0x00,0x06,0x04,0x08],
    '/': [0x01,0x02,0x02,0x04,0x08,0x08,0x10],
    "'": [0x04,0x04,0x00,0x00,0x00,0x00,0x00],
    '[': [0x0E,0x08,0x08,0x08,0x08,0x08,0x0E],
    ']': [0x0E,0x02,0x02,0x02,0x02,0x02,0x0E],
    '=': [0x00,0x00,0x1F,0x00,0x1F,0x00,0x00],
    '-': [0x00,0x00,0x00,0x1F,0x00,0x00,0x00],
    '0': [0x0E,0x11,0x13,0x15,0x19,0x11,0x0E],
    '1': [0x04,0x0C,0x04,0x04,0x04,0x04,0x0E],
    '2': [0x0E,0x11,0x01,0x06,0x08,0x10,0x1F],
    '3': [0x1E,0x01,0x01,0x0E,0x01,0x01,0x1E],
    '4': [0x02,0x06,0x0A,0x12,0x1F,0x02,0x02],
    '5': [0x1F,0x10,0x1E,0x01,0x01,0x11,0x0E],
    '6': [0x06,0x08,0x10,0x1E,0x11,0x11,0x0E],
    '7': [0x1F,0x01,0x02,0x04,0x08,0x08,0x08],
    '8': [0x0E,0x11,0x11,0x0E,0x11,0x11,0x0E],
    '9': [0x0E,0x11,0x11,0x0F,0x01,0x02,0x0C],
    '!': [0x04,0x04,0x04,0x04,0x04,0x00,0x04],
    '?': [0x0E,0x11,0x01,0x02,0x04,0x00,0x04],
    '*': [0x00,0x15,0x0E,0x1F,0x0E,0x15,0x00],
    '#': [0x0A,0x0A,0x1F,0x0A,0x1F,0x0A,0x0A],
    '%': [0x18,0x19,0x02,0x04,0x08,0x13,0x03],
    '^': [0x04,0x0A,0x11,0x00,0x00,0x00,0x00],
    '&': [0x0C,0x12,0x14,0x08,0x15,0x12,0x0D],
    '(': [0x02,0x04,0x08,0x08,0x08,0x04,0x02],
    ')': [0x08,0x04,0x02,0x02,0x02,0x04,0x08],
    '_': [0x00,0x00,0x00,0x00,0x00,0x00,0x1F],
    '+': [0x00,0x04,0x04,0x1F,0x04,0x04,0x00],
    '\\': [0x10,0x08,0x08,0x04,0x02,0x02,0x01],
    '`': [0x08,0x04,0x00,0x00,0x00,0x00,0x00],
    '~': [0x00,0x00,0x08,0x15,0x02,0x00,0x00],
}


class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(w * h * 3)
        r, g, b = bg
        for i in range(w * h):
            j = i * 3
            self.px[j] = r
            self.px[j+1] = g
            self.px[j+2] = b

    def set_px(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i] = color[0]
            self.px[i+1] = color[1]
            self.px[i+2] = color[2]

    def fill_rect(self, x0, y0, x1, y1, color):
        if x0 > x1: x0, x1 = x1, x0
        if y0 > y1: y0, y1 = y1, y0
        x0 = max(0, int(x0)); y0 = max(0, int(y0))
        x1 = min(self.w, int(x1)); y1 = min(self.h, int(y1))
        r,g,b = color
        for y in range(y0, y1):
            row = (y * self.w + x0) * 3
            n = x1 - x0
            if n <= 0: continue
            # fill row slice
            self.px[row:row+n*3] = bytes((r,g,b)) * n

    def fill_rect_alpha(self, x0, y0, x1, y1, color, alpha):
        # simple alpha blend; alpha 0-255
        if x0 > x1: x0, x1 = x1, x0
        if y0 > y1: y0, y1 = y1, y0
        x0 = max(0, int(x0)); y0 = max(0, int(y0))
        x1 = min(self.w, int(x1)); y1 = min(self.h, int(y1))
        r,g,b = color
        inv = 255 - alpha
        for y in range(y0, y1):
            base = y * self.w * 3
            for x in range(x0, x1):
                i = base + x*3
                self.px[i] = (self.px[i]*inv + r*alpha)//255
                self.px[i+1] = (self.px[i+1]*inv + g*alpha)//255
                self.px[i+2] = (self.px[i+2]*inv + b*alpha)//255

    def fill_ellipse(self, cx, cy, rx, ry, color):
        rx2 = rx*rx
        ry2 = ry*ry
        x0 = max(0, int(cx-rx)); x1 = min(self.w, int(cx+rx+1))
        y0 = max(0, int(cy-ry)); y1 = min(self.h, int(cy+ry+1))
        r,g,b = color
        for y in range(y0, y1):
            dy = y - cy
            dy2 = dy*dy
            # compute x range
            # (dx^2/rx2 + dy2/ry2) <= 1 => dx^2 <= rx2*(1-dy2/ry2)
            rem = rx2 * (ry2 - dy2)
            if rem < 0: continue
            # dx limit
            # dx <= sqrt(rem)/ry
            # integer approx
            limit = int((rem ** 0.5) / ry)
            xa = max(x0, int(cx-limit))
            xb = min(x1, int(cx+limit+1))
            if xb <= xa: continue
            row = (y * self.w + xa) * 3
            n = xb - xa
            self.px[row:row+n*3] = bytes((r,g,b)) * n

    def fill_circle(self, cx, cy, r, color):
        self.fill_ellipse(cx, cy, r, r, color)

    def fill_poly(self, pts, color):
        # scanline fill for simple polygon
        if not pts: return
        ys = [p[1] for p in pts]
        y_min = max(0, int(min(ys)))
        y_max = min(self.h-1, int(max(ys)))
        n = len(pts)
        for y in range(y_min, y_max+1):
            xs = []
            for i in range(n):
                x1,y1 = pts[i]
                x2,y2 = pts[(i+1)%n]
                if y1 == y2: continue
                if y1 > y2:
                    x1,y1,x2,y2 = x2,y2,x1,y1
                if y < y1 or y >= y2: continue
                # intersection
                x = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
                xs.append(x)
            xs.sort()
            for k in range(0, len(xs), 2):
                if k+1 >= len(xs): break
                xa = max(0, int(xs[k]))
                xb = min(self.w, int(xs[k+1]+1))
                if xb > xa:
                    row = (y*self.w + xa)*3
                    nn = xb-xa
                    r,g,b = color
                    self.px[row:row+nn*3] = bytes((r,g,b))*nn

    def fill_round_rect(self, x0, y0, x1, y1, rad, color):
        # simple rounded rect via rects + circles
        if x0 > x1: x0,x1=x1,x0
        if y0 > y1: y0,y1=y1,y0
        rad = int(min(rad, (x1-x0)/2, (y1-y0)/2))
        self.fill_rect(x0+rad, y0, x1-rad, y1, color)
        self.fill_rect(x0, y0+rad, x0+rad, y1-rad, color)
        self.fill_rect(x1-rad, y0+rad, x1, y1-rad, color)
        self.fill_circle(x0+rad, y0+rad, rad, color)
        self.fill_circle(x1-rad-1, y0+rad, rad, color)
        self.fill_circle(x0+rad, y1-rad-1, rad, color)
        self.fill_circle(x1-rad-1, y1-rad-1, rad, color)

    def stroke_rect(self, x0,y0,x1,y1, t, color):
        self.fill_rect(x0,y0,x1,y0+t,color)
        self.fill_rect(x0,y1-t,x1,y1,color)
        self.fill_rect(x0,y0,x0+t,y1,color)
        self.fill_rect(x1-t,y0,x1,y1,color)

    def draw_line(self, x0,y0,x1,y1, thickness, color):
        # Bresenham with thickness via filled circles
        dx = abs(x1-x0); dy = abs(y1-y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        r = max(1, thickness//2)
        while True:
            self.fill_circle(x0,y0,r,color)
            if x0 == x1 and y0 == y1: break
            e2 = 2*err
            if e2 > -dy:
                err -= dy; x0 += sx
            if e2 < dx:
                err += dx; y0 += sy

    def draw_text(self, x, y, text, scale, color, spacing=1):
        # scale = pixel size per font pixel
        cx = x
        for ch in text.lower():
            glyph = FONT.get(ch, FONT[' '])
            for row_i, rowbits in enumerate(glyph):
                for col in range(5):
                    if rowbits & (1 << (4-col)):
                        self.fill_rect(cx + col*scale, y + row_i*scale,
                                       cx + (col+1)*scale, y + (row_i+1)*scale, color)
            cx += (5 + spacing) * scale
        return cx


def draw_background(c: Canvas):
    # warm wall with subtle flat bands
    for y in range(H):
        # gentle vertical gradient by bands
        if y < 340:
            col = WALL
        elif y < 680:
            col = (242, 228, 208)
        else:
            col = WALL2
        row = y * W * 3
        c.px[row:row+W*3] = bytes(col) * W
    # soft corner shapes for depth (flat)
    c.fill_ellipse(120, 120, 260, 180, (248, 238, 224))
    c.fill_ellipse(920, 900, 260, 200, (232, 214, 192))
    # subtle floor line
    c.fill_rect(0, 860, W, 864, (220, 206, 188))


def draw_monitor(c: Canvas):
    # monitor stand
    c.fill_rect(470, 560, 554, 640, (70, 74, 84))
    c.fill_round_rect(400, 625, 624, 655, 10, (74, 78, 88))
    # outer frame
    c.fill_round_rect(90, 60, 934, 575, 28, MON_FRAME)
    c.fill_round_rect(100, 70, 924, 565, 22, MON_FRAME2)
    # screen bezel inner
    c.fill_rect(130, 105, 894, 520, SCREEN)
    # screen subtle gradient bands
    c.fill_rect(130, 105, 894, 180, (238, 248, 240))
    c.fill_rect(130, 420, 894, 520, (222, 238, 228))
    # screen glow border
    c.stroke_rect(130, 105, 894, 520, 3, (180, 210, 190))
    # tiny camera dot
    c.fill_circle(512, 87, 4, (90, 95, 105))


def draw_screen_gibberish(c: Canvas):
    # gibberish lines on screen, large enough for 300px thumbnail
    # Use multiple sizes/colors for variety
    lines = [
        ("hjkl;qwertyy  asdf;;..,,", 3, GIB1),
        ("mmnn..zzxx//  qwqwqw;;::", 3, GIB2),
        ("asdfasdfasdf  jkl;jkl;,,", 3, GIB1),
        (";;::..,,zzxx  vvbbnnmm??", 3, GIB3),
        ("ttyyuuioop[]  ;;''==--__", 3, GIB2),
        ("kdkd;;ssllaa  ..,,//\\\\##", 2, GIB3),
        ("qazwsx  edcrfv  tgbnhy!!", 2, GIB1),
    ]
    y = 122
    for text, scale, col in lines:
        # draw a faint highlight bar behind some lines
        if scale == 3:
            c.fill_rect(150, y-4, 874, y + 7*scale + 6, (225, 240, 228))
        c.draw_text(160, y, text, scale, col, spacing=1)
        y += 7*scale + (16 if scale == 3 else 12)
        if y > 440:
            break
    # blinking cursor block on a new line
    c.draw_text(160, y, "zz??;;  ..nnmm,,  xxzz;;", 2, GIB1, spacing=1)
    # cursor
    cx = 160 + len("zz??;;  ..nnmm,,  xxzz;;") * (5+1) * 2
    c.fill_rect(cx + 4, y-2, cx + 14, y + 16, (90, 150, 100))


def draw_keyboard(c: Canvas):
    # keyboard base / deck
    # shadow
    c.fill_round_rect(70, 700, 960, 1005, 26, (170, 160, 148))
    # deck
    c.fill_round_rect(60, 680, 964, 995, 26, KEYBOARD_DECK)
    c.fill_round_rect(68, 688, 956, 985, 22, KEYBOARD_DECK2)
    # top recessed area for keys
    c.fill_round_rect(88, 705, 936, 965, 16, (186, 182, 174))

    # draw keys grid
    rows = [
        ("`1234567890-=", 92, 718, 58, 44),
        ("qwertyuiop[]", 118, 770, 58, 44),
        ("asdfghjkl;'", 138, 822, 58, 44),
        ("zxcvbnm,./", 168, 874, 58, 44),
    ]
    # track key positions for paw placement
    key_positions = {}
    for row_chars, start_x, y, kw, kh in rows:
        x = start_x
        for ch in row_chars:
            key_positions[(row_chars, ch, x)] = (x, y, kw, kh)
            # key side (3d)
            c.fill_round_rect(x+2, y+4, x+kw-2, y+kh+6, 6, KEY_SIDE)
            # key top
            c.fill_round_rect(x, y, x+kw-4, y+kh, 6, KEY_TOP)
            # letter
            # small label
            lx = x + (kw-4)//2 - 3
            ly = y + kh//2 - 4
            c.draw_text(lx, ly, ch, 1, KEY_TEXT, spacing=0)
            x += kw + 6
    # space bar
    sx, sy, sw, sh = 300, 926, 360, 44
    c.fill_round_rect(sx+2, sy+4, sx+sw-2, sy+sh+6, 8, KEY_SIDE)
    c.fill_round_rect(sx, sy, sx+sw-4, sy+sh, 8, KEY_TOP)

    return key_positions


def draw_pressed_key(c: Canvas):
    # Pressed key: 'j' (asdf row, visible front-middle) - clearly depressed
    # Row asdfghjkl;' start 138, y 822, kw 58 kh 44, index of j is 6
    x = 138 + 6*(58+6)  # 522
    y = 822
    kw, kh = 58, 44
    # recessed shadow to show it is pushed down
    c.fill_round_rect(x-10, y-6, x+kw+10, y+kh+20, 8, (120, 116, 108))
    # visible darker rim around the depressed key
    c.fill_round_rect(x-5, y+1, x+kw+3, y+kh+15, 7, (135, 132, 124))
    # side (smaller because pressed)
    c.fill_round_rect(x+2, y+12, x+kw-2, y+kh+12, 6, (145, 141, 133))
    # top shifted down and darker/depressed (lighter than cat paw for contrast)
    c.fill_round_rect(x, y+10, x+kw-4, y+kh+8, 6, (168, 166, 158))
    # label, shifted with the key
    lx = x + (kw-4)//2 - 3
    ly = y + kh//2 - 4 + 10
    c.draw_text(lx, ly, "j", 1, (108, 106, 102), spacing=0)
    # small highlight on front lip to emphasize depression
    c.fill_rect(x+6, y+kh+6, x+kw-10, y+kh+8, (190, 188, 180))
    return (x + kw//2 - 2, y + kh//2 + 10)


def draw_cat(c: Canvas, paw_target):
    # Cat sits on keyboard, body blocking middle. Dark charcoal silhouette.
    # Ground shadow on keyboard deck
    c.fill_ellipse(530, 930, 300, 55, (150, 145, 132))

    # Tail - one clean unbroken charcoal curve resting on the keyboard (clearly a tail)
    # Continuous tapering sweep that stays attached to the body mass (no gaps/blobs).
    for i in range(40):
        t = i / 39.0
        tx = 700 + 55 * t - 5 * (t * t)
        ty = 818 + 38 * t + 10 * (t * t)
        r = 22 * (1 - t) + 8 * t
        c.fill_circle(int(tx), int(ty), int(r), CAT)
    # rounded tip resting on keyboard, connected
    c.fill_circle(748, 864, 8, CAT)
    c.fill_circle(752, 868, 7, CAT)

    # body - big rounded shape sitting on keyboard
    c.fill_ellipse(520, 760, 255, 175, CAT)
    # chest/upper body
    c.fill_ellipse(510, 640, 205, 155, CAT)

    # hind paws tucked at bottom sides on keyboard
    c.fill_ellipse(330, 900, 70, 38, CAT2)
    c.fill_ellipse(700, 900, 70, 38, CAT2)
    # little paw pads hints
    for px in [305, 330, 355]:
        c.fill_ellipse(px, 912, 10, 7, PAW_PAD)
    for px in [675, 700, 725]:
        c.fill_ellipse(px, 912, 10, 7, PAW_PAD)

    # Front left paw (viewer's right side) - CLEAR paw pressing a key on the keyboard.
    # This replaces the old ambiguous vertical band.
    kx, ky = paw_target
    # Arm/leg connects from the body down to the paw (same charcoal family, clearly attached).
    c.fill_ellipse(640, 760, 78, 62, CAT)      # shoulder/haunch connection into body
    c.fill_ellipse(625, 810, 62, 58, CAT2)     # foreleg
    c.fill_ellipse(600, 845, 52, 40, CAT2)     # lower leg leading to paw
    # Paw pad/hand planted on the pressed key (overlaps key; key remains visibly depressed)
    paw_cx, paw_cy = kx + 30, ky - 18
    c.fill_ellipse(paw_cx + 2, ky + 22, 44, 10, (150, 145, 130))  # contact shadow on keyboard
    # main paw pad shape (rounded, clearly a paw)
    c.fill_ellipse(paw_cx, paw_cy + 6, 46, 30, CAT2)
    c.fill_round_rect(paw_cx - 40, paw_cy - 18, paw_cx + 42, paw_cy + 24, 16, CAT2)
    # toe beans (pad marks) - read as paw
    c.fill_ellipse(paw_cx - 20, paw_cy + 14, 10, 8, PAW_PAD)
    c.fill_ellipse(paw_cx,      paw_cy + 18, 10, 8, PAW_PAD)
    c.fill_ellipse(paw_cx + 20, paw_cy + 14, 10, 8, PAW_PAD)
    c.fill_ellipse(paw_cx,      paw_cy - 2, 16, 12, PAW_PAD)
    # short toe-line marks to make it unmistakably a paw (not a blob)
    c.draw_line(paw_cx - 20, paw_cy - 18, paw_cx - 20, paw_cy - 6, 3, (92, 88, 96))
    c.draw_line(paw_cx,      paw_cy - 22, paw_cx,      paw_cy - 8, 3, (92, 88, 96))
    c.draw_line(paw_cx + 20, paw_cy - 18, paw_cx + 20, paw_cy - 6, 3, (92, 88, 96))
    # toe bumps at top edge
    c.fill_ellipse(paw_cx - 20, paw_cy - 20, 11, 9, CAT2)
    c.fill_ellipse(paw_cx,      paw_cy - 24, 11, 9, CAT2)
    c.fill_ellipse(paw_cx + 20, paw_cy - 20, 11, 9, CAT2)
    # ensure depressed key is still visible around/under paw (contrast)
    c.fill_round_rect(kx - 18, ky + 16, kx + 10, ky + 22, 3, (168, 166, 158))
    c.fill_round_rect(kx - 20, ky - 2, kx - 8, ky + 10, 2, (168, 166, 158))

    # Front right paw (viewer's left) tucked/resting on keyboard edge (secondary)
    c.fill_ellipse(420, 835, 58, 44, CAT2)
    c.fill_ellipse(395, 885, 50, 30, CAT2)
    c.fill_ellipse(392, 912, 42, 24, CAT2)
    for px in [372, 392, 412]:
        c.fill_ellipse(px, 920, 9, 6, PAW_PAD)

    # ears
    # left ear
    c.fill_poly([(340, 520), (420, 330), (500, 480)], CAT)
    c.fill_poly([(365, 500), (420, 365), (475, 475)], CAT_EAR_IN)
    # right ear
    c.fill_poly([(540, 480), (620, 330), (700, 520)], CAT)
    c.fill_poly([(565, 475), (620, 365), (675, 500)], CAT_EAR_IN)

    # head - big round face (carries emotion)
    c.fill_ellipse(520, 560, 210, 185, CAT)
    # cheeks slightly lighter
    c.fill_ellipse(440, 610, 70, 55, CAT2)
    c.fill_ellipse(600, 610, 70, 55, CAT2)
    # muzzle area
    c.fill_ellipse(520, 620, 110, 80, (72, 74, 82))

    return (520, 560)


def draw_face(c: Canvas):
    # The soul: innocent "who, me?" denial
    # Rounder, wider eyes looking up-and-to-the-side
    ex1, ey1 = 430, 522
    ex2, ey2 = 610, 522

    # eye whites (rounder/wider)
    c.fill_ellipse(ex1, ey1, 76, 82, WHITE)
    c.fill_ellipse(ex2, ey2, 76, 82, WHITE)

    # pupils - looking up and to the side (viewer's left/up) = innocent side-glance
    px_off = -18
    py_off = -24
    c.fill_ellipse(ex1 + px_off, ey1 + py_off, 30, 34, PUPIL)
    c.fill_ellipse(ex2 + px_off, ey2 + py_off, 30, 34, PUPIL)

    # eye highlights (big innocent sparkle)
    c.fill_circle(ex1 + px_off - 10, ey1 + py_off - 12, 12, EYE_HI)
    c.fill_circle(ex2 + px_off - 10, ey2 + py_off - 12, 12, EYE_HI)
    c.fill_circle(ex1 + px_off + 10, ey1 + py_off + 10, 5, EYE_HI)
    c.fill_circle(ex2 + px_off + 10, ey2 + py_off + 10, 5, EYE_HI)

    # upper eyelids - gentle, relaxed (not squeezed/anxious)
    c.fill_ellipse(ex1, ey1 - 58, 82, 24, CAT)
    c.fill_ellipse(ex2, ey2 - 58, 82, 24, CAT)
    # lower lids subtle
    c.fill_ellipse(ex1, ey1 + 66, 74, 16, CAT)
    c.fill_ellipse(ex2, ey2 + 66, 74, 16, CAT)

    # gentle raised-relaxed brows
    c.draw_line(365, 442, 470, 432, 4, BROW)
    c.draw_line(570, 432, 675, 442, 4, BROW)

    # nose
    nose_pts = [(520, 592), (502, 614), (538, 614)]
    c.fill_poly(nose_pts, NOSE)
    c.fill_ellipse(514, 600, 5, 3, (170, 150, 160))

    # mouth - tiny calm closed smile with slight smirk
    c.draw_line(500, 632, 520, 638, 3, MOUTH)
    c.draw_line(520, 638, 545, 630, 3, MOUTH)

    # whiskers (splayed)
    c.draw_line(470, 602, 340, 582, 3, WHISKER)
    c.draw_line(470, 617, 335, 617, 3, WHISKER)
    c.draw_line(470, 632, 345, 652, 3, WHISKER)
    c.draw_line(570, 602, 700, 582, 3, WHISKER)
    c.draw_line(570, 617, 705, 617, 3, WHISKER)
    c.draw_line(570, 632, 695, 652, 3, WHISKER)

    # whisker dots
    for dx, dy in [(-30,-5), (-20,5), (-10,-2), (10,-2), (20,5), (30,-5)]:
        c.fill_circle(520+dx, 625+dy, 3, (100, 98, 106))

    # small sweat drop (kept, but smaller/calm)
    sx, sy = 704, 486
    c.fill_circle(sx, sy+12, 8, SWEAT)
    c.fill_poly([(sx, sy), (sx-7, sy+12), (sx+7, sy+12)], SWEAT)
    c.fill_circle(sx-2, sy+10, 3, SWEAT2)

    # blush marks (subtle innocence)
    c.fill_ellipse(372, 592, 22, 12, (120, 95, 100))
    c.fill_ellipse(668, 592, 22, 12, (120, 95, 100))


def draw_extra_details(c: Canvas):
    # a few floating "guilty but cute" marks - small flat shapes, not text
    # little sparkle near eyes
    c.fill_rect(308, 470, 314, 488, (255, 245, 220))
    c.fill_rect(302, 476, 320, 482, (255, 245, 220))
    c.fill_rect(730, 455, 736, 473, (255, 245, 220))
    c.fill_rect(724, 461, 742, 467, (255, 245, 220))

    # keyboard cable hint
    c.draw_line(860, 992, 920, 1012, 6, (120, 118, 114))
    c.draw_line(920, 1012, 980, 1005, 6, (120, 118, 114))


def encode_png_rgb(width: int, height: int, rgb: bytes) -> bytes:
    # Minimal deterministic PNG encoder (RGB, no alpha, filter 0)
    def chunk(tag: bytes, data: bytes) -> bytes:
        c = struct.pack(">I", len(data)) + tag + data
        crc = zlib.crc32(tag)
        crc = zlib.crc32(data, crc) & 0xFFFFFFFF
        return c + struct.pack(">I", crc)

    raw = bytearray()
    row_bytes = width * 3
    for y in range(height):
        raw.append(0)  # filter type 0
        start = y * row_bytes
        raw.extend(rgb[start:start+row_bytes])
    # fixed compression settings for determinism
    comp = zlib.compress(bytes(raw), level=9)
    out = bytearray()
    out.extend(b"\x89PNG\r\n\x1a\n")
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)  # 8-bit RGB
    out.extend(chunk(b"IHDR", ihdr))
    out.extend(chunk(b"IDAT", comp))
    out.extend(chunk(b"IEND", b""))
    return bytes(out)


def main():
    c = Canvas(W, H, WALL)
    draw_background(c)
    draw_monitor(c)
    draw_screen_gibberish(c)
    draw_keyboard(c)
    paw_target = draw_pressed_key(c)
    draw_cat(c, paw_target)
    draw_face(c)
    draw_extra_details(c)

    png = encode_png_rgb(W, H, bytes(c.px))
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        f.write(png)
    print(OUT_PATH)


if __name__ == "__main__":
    main()
