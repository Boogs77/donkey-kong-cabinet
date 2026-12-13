"""Draws the assembly diagram: writes wiring.svg next to this file."""

from pathlib import Path

W, H = 1123, 794  # A4 landscape at 96 dpi
BLUE = "#1414d8"
out = []


def rect(x, y, w, h, fill="none", stroke="none", sw=1, rx=0, extra=""):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
               f'stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def circle(x, y, r, fill, stroke="none", sw=1):
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def line(x1, y1, x2, y2, color, sw=1, extra=""):
    out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" {extra}/>')


def text(x, y, s, size=12, color="#000", anchor="start", bold=True, extra=""):
    weight = "bold" if bold else "normal"
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
               f'font-weight="{weight}" {extra}>{s}</text>')


def label(x, y, s, size=12, anchor="start"):
    text(x, y, s, size, "#000", anchor)


def wire(points, color, sw=4):
    d = " ".join(f"{x},{y}" for x, y in points)
    out.append(f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"/>')
    for x, y in (points[0], points[-1]):
        circle(x, y, 5, color)


def frame():
    rect(0, 0, W, H, "#fff")
    rect(14, 14, W - 28, H - 28, stroke="#8b1a1a")
    rect(28, 28, W - 56, H - 56, stroke="#8b1a1a")
    step = (W - 56) / 5
    for i in range(5):
        for y in (25, H - 17):
            text(28 + step * i + step / 2, y, i + 1, 9, "#8b1a1a", "middle", False)
        for y1, y2 in ((14, 28), (H - 28, H - 14)):
            line(28 + step * (i + 1), y1, 28 + step * (i + 1), y2, "#8b1a1a")
    step = (H - 56) / 4
    for i, letter in enumerate("ABCD"):
        for x in (21, W - 21):
            text(x, 28 + step * i + step / 2, letter, 9, "#8b1a1a", "middle", False)
        if i < 3:
            for x1, x2 in ((14, 28), (W - 28, W - 14)):
                line(x1, 28 + step * (i + 1), x2, 28 + step * (i + 1), "#8b1a1a")


def title():
    text(W / 2, 112, "DONKEY KONG CABINET", 52, anchor="middle")


def pc():
    rect(96, 250, 250, 300, "#2b2f36", "#000", 2, 8)
    rect(120, 275, 200, 26, "#1a1d22", "#555", 1, 3)
    rect(120, 310, 200, 26, "#1a1d22", "#555", 1, 3)
    circle(221, 385, 22, "#c9ccd1", "#555", 3)
    text(221, 440, "CABINET PC", 16, "#fff", "middle")
    text(221, 462, "runs the games", 11, "#fff", "middle", False)
    rect(320, 480, 26, 40, "#c9ccd1", "#555", 1, 2)
    text(312, 505, "USB", 11, "#fff", "end")


def nodemcu():
    rect(720, 205, 220, 400, "#1c1c22", "#000", 2, 6)
    rect(780, 212, 100, 130, "#14213d", "#444")
    out.append('<path d="M790 236 V220 H804 V236 H818 V220 H832 V236 H846 V220 H860 V236 H870" fill="none" stroke="#c9a227" stroke-width="3"/>')
    rect(792, 246, 76, 88, "#c3c7cc", "#777", 1, 3)
    text(830, 288, "ESP-12E", 12, anchor="middle")
    text(830, 304, "ESP8266", 10, anchor="middle", bold=False)
    left = ["A0", "G", "VU", "S3", "S2", "S1", "SC", "S0", "SK", "GND", "3V3", "EN", "RST", "GND", "VIN"]
    right = ["D0", "D1", "D2", "D3", "D4", "3V3", "GND", "D5", "D6", "D7", "D8", "RX", "TX", "GND", "3V3"]
    for i, (a, b) in enumerate(zip(left, right)):
        y = 250 + i * 21
        circle(735, y, 5, "#d4af37")
        circle(925, y, 5, "#d4af37")
        text(745, y + 4, a, 9, "#fff")
        text(915, y + 4, b, 9, "#fff", "end")
    rect(805, 585, 50, 30, "#c9ccd1", "#666", 1, 3)
    text(830, 190, "NodeMCU V3 LoLin (ESP8266)", 13, anchor="middle")


def mains():
    rect(96, 620, 44, 70, "#2f9e44", "#14532d", 2, 3)
    text(118, 710, "MAINS 230 V AC", 12, anchor="middle")
    rect(220, 615, 110, 80, "#f4f4f4", "#555", 2, 12)
    circle(275, 645, 16, "#ddd", "#555", 2)
    circle(269, 645, 3, "#333")
    circle(281, 645, 3, "#333")
    text(275, 684, "Shelly Plug S", 11, anchor="middle")
    wire([(140, 655), (220, 655)], "#7a4419", 6)
    wire([(275, 615), (275, 550)], "#7a4419", 6)
    text(345, 648, "switched by Home Assistant", 11)
    text(345, 664, "it powers the whole cabinet", 11, bold=False)


def wiring():
    wire([(346, 500), (545, 500), (545, 660), (830, 660), (830, 615)], "#1565ff", 7)
    text(560, 650, "USB cable: power and serial data", 13)
    text(560, 684, "9600 baud, one line per game: rom;title + CR LF", 11, bold=False)


def extras():
    rect(440, 250, 215, 132, "#f4f4f4", "#555", 2, 8)
    text(455, 276, "WiFi", 14)
    for i, row in enumerate(("Home Assistant", "gets the running game", "web page with the", "game artwork")):
        text(455, 300 + i * 19, row, 12, bold=False)
    for r in (14, 26, 38):
        out.append(f'<path d="M{672} {316 - r} A{r} {r} 0 0 1 {672} {316 + r}" fill="none" stroke="#1565ff" stroke-width="3"/>')


def title_block():
    x, y = 780, 708
    rect(x, y, 315, 58, stroke="#8b1a1a")
    line(x, y + 24, x + 315, y + 24, "#8b1a1a")
    line(x, y + 41, x + 315, y + 41, "#8b1a1a")
    line(x + 250, y, x + 250, y + 58, "#8b1a1a")
    text(x + 8, y + 16, "TITLE:", 9, "#8b1a1a", bold=False)
    text(x + 145, y + 17, "DONKEY KONG CABINET", 13, anchor="middle")
    text(x + 258, y + 16, "REV: 1.0", 10, BLUE, bold=False)
    text(x + 8, y + 36, "Project: github.com/Boogs77", 10, bold=False)
    text(x + 258, y + 36, "Sheet: 1/1", 10, bold=False)
    text(x + 8, y + 53, "Date: 2026-12-13", 10, bold=False)
    text(x + 120, y + 53, "Drawn by: Boogs77", 10, bold=False)


frame()
title()
pc()
nodemcu()
extras()
mains()
wiring()
title_block()

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="Verdana, DejaVu Sans, sans-serif">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_name("wiring.svg").write_text(svg, encoding="utf-8")
