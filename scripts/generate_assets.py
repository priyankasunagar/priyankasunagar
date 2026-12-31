#!/usr/bin/env python3
"""Generate the original animated artwork used by Priyanka's GitHub profile."""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"
BG = (8, 12, 19)
PANEL = (13, 20, 30)
WHITE = (232, 241, 248)
MUTED = (131, 153, 170)
CYAN = (52, 213, 235)
BLUE = (63, 139, 255)
FPS_MS = 90


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (["DejaVuSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf"] if bold else
                  ["DejaVuSans.ttf", "arial.ttf", "Arial.ttf"])
    for name in candidates:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def base(w: int, h: int, frame: int = 0, grid: bool = True) -> Image.Image:
    im = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(im)
    if grid:
        for x in range(0, w, 32):
            d.line((x, 0, x, h), fill=(13, 22, 33), width=1)
        for y in range(0, h, 32):
            d.line((0, y, w, y), fill=(13, 22, 33), width=1)
    # Moving scanline and sparse technical particles.
    y = (frame * 7) % h
    d.line((0, y, w, y), fill=(12, 45, 59), width=1)
    random.seed(frame // 2)
    for _ in range(max(4, w // 150)):
        x, py = random.randrange(w), random.randrange(h)
        d.ellipse((x, py, x + 2, py + 2), fill=(20, 92, 112))
    return im


def save_gif(name: str, frames: list[Image.Image], duration: int = FPS_MS) -> None:
    if not frames:
        raise ValueError(f"No frames generated for {name}")
    path = OUT / name
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=duration,
                   loop=0, optimize=True, disposal=2)
    print(f"created {path.name}: {path.stat().st_size:,} bytes, {len(frames)} frames")


def label(draw: ImageDraw.ImageDraw, xy: tuple[int, int], text: str, size: int = 14,
          color: tuple[int, int, int] = MUTED, bold: bool = False) -> None:
    draw.text(xy, text, font=font(size, bold), fill=color)


def hero() -> None:
    frames = []
    w, h = 1200, 340
    for i in range(24):
        im = base(w, h, i)
        d = ImageDraw.Draw(im)
        d.rectangle((32, 28, w - 32, h - 28), outline=(27, 49, 65), width=1)
        d.rectangle((32, 28, w - 32, 66), fill=(12, 21, 31))
        for x, c in zip((53, 70, 87), ((255, 95, 86), (255, 189, 46), (39, 201, 63))):
            d.ellipse((x, 43, x + 8, 51), fill=c)
        label(d, (108, 41), "PRIYANKA / PROFILE.SYS", 12, MUTED)
        label(d, (76, 103), "PRIYANKA SUNAGAR", 46, WHITE, True)
        d.rectangle((78, 169, 78 + 90 + (i % 4) * 4, 172), fill=CYAN)
        label(d, (78, 193), "AI & DATA SCIENCE", 21, CYAN, True)
        label(d, (78, 236), "PYTHON   /   DATA ANALYTICS   /   MACHINE LEARNING", 15, MUTED)
        # Animated signal bars and orbiting nodes.
        for j in range(12):
            x = 890 + j * 17
            bh = 20 + int(34 * abs(math.sin((i + j * 2) * .22)))
            d.rounded_rectangle((x, 272 - bh, x + 7, 272), radius=3,
                                fill=CYAN if j % 3 == 0 else (34, 91, 117))
        cx, cy = 1010, 157
        for radius, phase in ((54, 0), (86, 1.7)):
            for n in range(3):
                a = i * .15 + phase + n * math.tau / 3
                x, y = cx + math.cos(a) * radius, cy + math.sin(a) * radius
                d.line((cx, cy, x, y), fill=(25, 73, 96), width=1)
                d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=CYAN)
        d.ellipse((cx - 17, cy - 17, cx + 17, cy + 17), outline=BLUE, width=2)
        frames.append(im)
    save_gif("hero.gif", frames)


def architecture() -> None:
    w, h, frames = 1000, 300, []
    boxes = [(50, 112, "INGEST", "sources"), (250, 112, "PROCESS", "clean + validate"),
             (450, 112, "MODEL", "features + logic"), (650, 112, "INSIGHT", "analysis"),
             (850, 112, "SERVE", "decisions")]
    for i in range(24):
        im = base(w, h, i); d = ImageDraw.Draw(im)
        label(d, (35, 28), "DATA FLOW / REFERENCE ARCHITECTURE", 13, CYAN, True)
        for x, y, title, sub in boxes:
            d.rounded_rectangle((x, y, x + 112, y + 76), radius=8, fill=PANEL,
                                outline=(37, 83, 105), width=1)
            label(d, (x + 13, y + 19), title, 13, WHITE, True)
            label(d, (x + 13, y + 43), sub, 10, MUTED)
        for j in range(4):
            x0 = boxes[j][0] + 114
            x1 = boxes[j + 1][0] - 7
            d.line((x0, 150, x1, 150), fill=(36, 82, 105), width=2)
            px = x0 + ((i * 8 + j * 11) % max(1, (x1 - x0)))
            d.ellipse((px - 4, 146, px + 4, 154), fill=CYAN)
        label(d, (50, 228), "OBSERVABILITY", 11, MUTED)
        d.line((166, 238, 945, 238), fill=(26, 51, 67), width=1)
        for j in range(14):
            x = 170 + j * 55
            y = 238 - int((18 + (j % 4) * 6) * abs(math.sin((i + j * 2) * .2)))
            d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=BLUE)
        frames.append(im)
    save_gif("architecture.gif", frames)


def divider() -> None:
    frames = []
    for i in range(20):
        im = Image.new("RGB", (1200, 48), BG); d = ImageDraw.Draw(im)
        d.line((20, 24, 1180, 24), fill=(28, 50, 64), width=1)
        center = 20 + (i * 52) % 1160
        for offset in range(-90, 91, 9):
            x = center + offset
            if 20 < x < 1180:
                strength = max(0, 1 - abs(offset) / 100)
                col = (int(23 + 25 * strength), int(61 + 150 * strength), int(75 + 160 * strength))
                d.line((x, 20, x, 28), fill=col, width=2)
        d.ellipse((center - 3, 21, center + 3, 27), fill=CYAN)
        frames.append(im)
    save_gif("divider.gif", frames, 100)


def footer() -> None:
    frames = []
    for i in range(24):
        im = base(1200, 180, i); d = ImageDraw.Draw(im)
        d.line((70, 44, 1130, 44), fill=(27, 57, 73), width=1)
        label(d, (74, 68), "THANKS FOR VISITING", 25, WHITE, True)
        label(d, (75, 109), "BUILDING WITH DATA. LEARNING WITH INTENT.", 15, MUTED)
        x = 935 + int(65 * math.sin(i * math.tau / 24))
        d.line((930, 93, 1100, 93), fill=(29, 67, 86), width=2)
        d.ellipse((x - 7, 86, x + 7, 100), fill=CYAN)
        label(d, (74, 146), "PRIYANKA SUNAGAR   /   BELAGAVI, INDIA", 10, (75, 119, 140))
        frames.append(im)
    save_gif("footer.gif", frames)


def highlights() -> None:
    frames = []
    items = [("TOP 10", "HACK GENESIS 2026"), ("TOP 15", "CODEBHARAT 2026 / DOMAIN")]
    for i in range(24):
        im = base(900, 210, i); d = ImageDraw.Draw(im)
        label(d, (30, 20), "SELECTED HIGHLIGHTS", 12, CYAN, True)
        for idx, (x, item) in enumerate(zip((36, 465), items)):
            title, sub = item
            d.rounded_rectangle((x, 57, x + 398, 180), radius=10, fill=PANEL,
                                outline=(35, 76, 96), width=1)
            d.rectangle((x, 57, x + 4, 180), fill=CYAN if idx == 0 else BLUE)
            label(d, (x + 24, 78), title, 32, WHITE, True)
            label(d, (x + 26, 130), sub, 13, MUTED, True)
            pulse = 4 + int(3 * abs(math.sin(i * .3 + idx)))
            d.ellipse((x + 360 - pulse, 78 - pulse, x + 360 + pulse, 78 + pulse), fill=CYAN)
        frames.append(im)
    save_gif("highlights.gif", frames)


def terminal() -> None:
    frames = []
    lines = ["$ whoami", "priyanka_sunagar", "$ focus --now", "data analytics + applied AI", "$ status", "learning / building / iterating"]
    for i in range(36):
        im = base(900, 260, i); d = ImageDraw.Draw(im)
        d.rounded_rectangle((25, 22, 875, 238), radius=10, fill=(9, 15, 23), outline=(36, 66, 83))
        for x, c in zip((46, 63, 80), ((255, 95, 86), (255, 189, 46), (39, 201, 63))):
            d.ellipse((x, 39, x + 8, 47), fill=c)
        label(d, (110, 36), "session / introduction", 11, MUTED)
        for row, line in enumerate(lines):
            shown = line if row < i // 6 else (line[:max(0, i % 6 * 5)] if row == i // 6 else "")
            if shown:
                color = CYAN if shown.startswith("$") else WHITE
                label(d, (52, 73 + row * 26), shown, 16, color, shown.startswith("$"))
        if i % 12 < 8:
            d.rectangle((52 + (len(lines[min(i // 6, 5)]) * 9), 215, 60 + (len(lines[min(i // 6, 5)]) * 9), 232), fill=CYAN)
        frames.append(im)
    save_gif("terminal.gif", frames)


def ticker() -> None:
    frames = []
    text = "CURRENT FOCUS   /   PYTHON   •   DATA ANALYTICS   •   MACHINE LEARNING   •   SQL   •   BUILDING RESPONSIBLE DATA PRODUCTS   /   "
    f = font(15, True)
    width = 1100
    for i in range(32):
        im = Image.new("RGB", (1200, 58), BG); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 1199, 57), fill=(11, 18, 27))
        d.line((0, 1, 1199, 1), fill=(32, 65, 83)); d.line((0, 56, 1199, 56), fill=(32, 65, 83))
        x = 120 - (i * 11 % 510)
        while x < 1200:
            d.text((x, 19), text, font=f, fill=CYAN)
            x += 1080
        label(d, (22, 20), ">", 15, WHITE, True)
        frames.append(im)
    save_gif("ticker.gif", frames, 85)


def wave() -> None:
    frames = []
    w, h = 1200, 125
    for i in range(24):
        im = Image.new("RGB", (w, h), BG); d = ImageDraw.Draw(im)
        for y in range(15, h, 22): d.line((0, y, w, y), fill=(13, 23, 34))
        pts = []
        for x in range(w):
            y = 62 + 24 * math.sin(x * .012 + i * .22) + 8 * math.sin(x * .037 - i * .15)
            pts.append((x, int(y)))
        d.line(pts, fill=(24, 103, 128), width=2)
        for x in range(30, w, 75):
            y = pts[x][1]
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=CYAN)
        frames.append(im)
    save_gif("wave.gif", frames, 90)


def main() -> int:
    try:
        OUT.mkdir(parents=True, exist_ok=True)
        for generator in (hero, architecture, divider, footer, highlights, terminal, ticker, wave):
            generator()
        print("All 8 animated profile assets generated successfully.")
        return 0
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"Asset generation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
