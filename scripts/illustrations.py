"""Draw the green-and-gold line illustrations used on treatment pages.

Run:  python3 scripts/illustrations.py
Writes assets/detail-<name>.svg for every figure defined below, in the same
style as the hand-made gynecomastia diagrams (640x400, dark green, cream lines,
gold labels with leader lines).
"""
from pathlib import Path

GOLD = "#C9A24E"
LINE = "rgba(251,248,243,.82)"
SOFT = "rgba(251,248,243,.35)"
MUTED = "rgba(251,248,243,.66)"
FONT = "Helvetica Neue,Arial,sans-serif"
OUT = Path(__file__).resolve().parent.parent / "assets"


def frame(label, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" width="640" height="400" role="img" aria-label="{label}">
<defs><linearGradient id="bg" x1="0" y1="0" x2=".2" y2="1"><stop offset="0" stop-color="#123326"/><stop offset="1" stop-color="#071710"/></linearGradient>
<radialGradient id="glow" cx="50%" cy="45%" r="55%"><stop offset="0" stop-color="rgba(201,162,78,.12)"/><stop offset="1" stop-color="rgba(201,162,78,0)"/></radialGradient></defs>
<rect width="640" height="400" fill="url(#bg)"/><rect width="640" height="400" fill="url(#glow)"/>
{body}
</svg>
'''


def line(d, stroke=LINE, w=2.5, dash=None, fill="none"):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"{da}/>'


def label(x, y, px, py, title, note, side="left"):
    """Gold title + muted note at (x, y); leader line to the point (px, py)."""
    if side == "left":
        tx, anchor, elbow = 14, "start", 120
    else:
        tx, anchor, elbow = 626, "end", 520
    return (
        f'<path d="M{tx},{y + 10} L{elbow},{y + 10} L{px},{py}" stroke="{GOLD}" stroke-width="1.4" fill="none"/>'
        f'<circle cx="{px}" cy="{py}" r="4" fill="{GOLD}"/>'
        f'<text x="{tx}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="13" letter-spacing="1.6" fill="{GOLD}" font-weight="600">{title}</text>'
        f'<text x="{tx}" y="{y + 32}" text-anchor="{anchor}" font-family="{FONT}" font-size="11.5" letter-spacing="0.3" fill="{MUTED}">{note}</text>'
    )


# ---- shared figures -------------------------------------------------------

def female_torso():
    """Front view of a female abdomen from ribs to hips, centred on x=320."""
    left = "M206,0 C214,60 236,110 238,160 C240,210 214,262 196,320 C188,350 186,378 186,400"
    right = "M434,0 C426,60 404,110 402,160 C400,210 426,262 444,320 C452,350 454,378 454,400"
    return "".join([
        f'<path d="{left} L454,400 C454,378 452,350 444,320 C426,262 400,210 402,160 C404,110 426,60 434,0 Z" fill="rgba(251,248,243,.05)"/>',
        line(left),
        line(right),
        line("M250,34 C284,56 356,56 390,34", SOFT, 1.5),          # lower ribs
        line("M204,356 C260,338 380,338 436,356", SOFT, 1.5),       # underwear line
    ])


def navel(cx=320, cy=190):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="5" ry="8" fill="rgba(251,248,243,.10)" stroke="{LINE}" stroke-width="2"/>'


# ---- figures --------------------------------------------------------------

def tummy_tuck_assessment():
    body = female_torso() + navel()
    # loose skin hanging over the lower belly
    body += '<path d="M222,262 C236,330 404,330 418,262 C392,300 248,300 222,262 Z" fill="rgba(201,162,78,.24)"/>'
    body += line("M222,262 C236,330 404,330 418,262", LINE, 2.5)
    # separated rectus muscles
    body += line("M300,70 C296,140 294,220 298,300", GOLD, 2, "7 7")
    body += line("M340,70 C344,140 346,220 342,300", GOLD, 2, "7 7")
    body += line("M306,150 L334,150 M306,150 l6,-5 M306,150 l6,5 M334,150 l-6,-5 M334,150 l-6,5", GOLD, 1.6)
    body += label(14, 120, 300, 150, "MUSCLE GAP", "Separated after pregnancy", "left")
    body += label(626, 262, 408, 290, "LOOSE SKIN", "Hangs over the lower belly", "right")
    return frame("Tummy tuck assessment: loose lower skin and separated abdominal muscles", body)


def tummy_tuck_plan():
    body = female_torso()
    # skin removed between the navel and the scar line
    body += '<path d="M246,214 C290,204 350,204 394,214 C406,240 418,270 426,300 C380,340 260,340 214,300 C222,270 234,240 246,214 Z" fill="rgba(201,162,78,.18)" stroke="#C9A24E" stroke-width="1.5" stroke-dasharray="5 6"/>'
    # low scar, hidden under underwear
    body += line("M214,300 C260,340 380,340 426,300", GOLD, 3)
    # muscle repair stitches
    body += line("M320,70 L320,300", SOFT, 1.5, "4 6")
    for y in [86, 108, 130, 152, 216, 238, 260, 282]:
        body += line(f"M308,{y} L332,{y + 11}", GOLD, 1.8)
    # new navel opening
    body += navel(320, 190)
    body += label(14, 110, 316, 120, "MUSCLE REPAIR", "Stitched back together", "left")
    body += label(626, 200, 404, 262, "SKIN REMOVED", "Between navel and scar", "right")
    body += label(14, 300, 250, 324, "LOW SCAR", "Hidden under underwear", "left")
    return frame("Tummy tuck plan: muscle repair, area of skin removed and a low hip-to-hip scar", body)


FIGURES = {
    "tummy-tuck-assessment": tummy_tuck_assessment,
    "tummy-tuck-plan": tummy_tuck_plan,
}

if __name__ == "__main__":
    for name, draw in FIGURES.items():
        path = OUT / f"detail-{name}.svg"
        path.write_text(draw())
        print("wrote", path.relative_to(OUT.parent))
