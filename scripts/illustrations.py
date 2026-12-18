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


def scaled(body, k=.8, cx=320, cy=200):
    """Shrink a figure around the centre so labels have room at the sides."""
    return f'<g transform="translate({cx},{cy}) scale({k}) translate({-cx},{-cy})">{body}</g>'


def label(x, y, px, py, title, note, side="left", k=1, cx=320, cy=200):
    """Gold title + muted note at (x, y); leader line to the point (px, py).
    k: scale of the figure the point belongs to (see scaled())."""
    px, py = round(cx + (px - cx) * k, 1), round(cy + (py - cy) * k, 1)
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


def female_chest():
    """Front view of a female chest, shoulders to waist, centred on x=320."""
    parts = [
        '<path d="M212,150 C222,230 236,300 232,400 L408,400 C404,300 418,230 428,150 C400,90 240,90 212,150 Z" fill="rgba(251,248,243,.05)"/>',
        line("M292,0 C292,28 286,44 262,52 C222,62 188,74 176,108 C166,136 164,170 164,210 C164,270 166,340 168,400"),
        line("M348,0 C348,28 354,44 378,52 C418,62 452,74 464,108 C474,136 476,170 476,210 C476,270 474,340 472,400"),
        line("M202,150 C206,230 206,320 204,400"),
        line("M438,150 C434,230 434,320 436,400"),
        line("M214,160 C210,226 236,264 274,264 C298,264 314,246 318,224", LINE, 2.5),
        line("M426,160 C430,226 404,264 366,264 C342,264 326,246 322,224", LINE, 2.5),
        line("M320,80 L320,320", SOFT, 1.5),
    ]
    for cx in (270, 370):
        parts.append(f'<circle cx="{cx}" cy="226" r="8" fill="rgba(251,248,243,.10)" stroke="{LINE}" stroke-width="2"/>')
    return "".join(parts)


def female_figure():
    """Female torso from shoulders to hips, smaller, for whole-body plans."""
    return "".join([
        '<path d="M236,96 C246,170 266,210 266,236 C266,286 240,330 232,400 L408,400 C400,330 374,286 374,236 C374,210 394,170 404,96 C380,60 260,60 236,96 Z" fill="rgba(251,248,243,.05)"/>',
        line("M298,0 C298,16 292,26 276,32 C248,40 226,50 218,72 C212,90 212,120 214,150"),
        line("M342,0 C342,16 348,26 364,32 C392,40 414,50 422,72 C428,90 428,120 426,150"),
        line("M236,96 C246,170 266,210 266,236 C266,286 240,330 232,400"),
        line("M404,96 C394,170 374,210 374,236 C374,286 400,330 408,400"),
        line("M242,104 C240,146 256,168 282,168 C298,168 308,156 312,142", LINE, 2.2),
        line("M398,104 C400,146 384,168 358,168 C342,168 332,156 328,142", LINE, 2.2),
        f'<circle cx="282" cy="144" r="6" fill="rgba(251,248,243,.10)" stroke="{LINE}" stroke-width="1.8"/>',
        f'<circle cx="358" cy="144" r="6" fill="rgba(251,248,243,.10)" stroke="{LINE}" stroke-width="1.8"/>',
        navel(320, 268),
        line("M244,372 C280,358 360,358 396,372", SOFT, 1.5),
    ])


def mummy_makeover_areas():
    body = female_figure()
    body += '<ellipse cx="282" cy="146" rx="44" ry="34" fill="none" stroke="#C9A24E" stroke-width="2" stroke-dasharray="7 7"/>'
    body += '<path d="M262,300 C290,336 350,336 378,300 C368,320 272,320 262,300 Z" fill="rgba(201,162,78,.24)"/>'
    body += line("M262,300 C290,336 350,336 378,300", LINE, 2.2)
    body += '<ellipse cx="274" cy="250" rx="16" ry="34" fill="rgba(201,162,78,.18)" stroke="#C9A24E" stroke-width="1.5" stroke-dasharray="5 6"/>'
    body += '<ellipse cx="366" cy="250" rx="16" ry="34" fill="rgba(201,162,78,.18)" stroke="#C9A24E" stroke-width="1.5" stroke-dasharray="5 6"/>'
    body += label(14, 110, 240, 140, "BREASTS", "Volume loss or sagging", "left")
    body += label(14, 290, 266, 266, "FLANKS", "Stubborn fat", "left")
    body += label(626, 280, 370, 316, "TUMMY", "Loose skin, muscle gap", "right")
    return frame("Mummy makeover assessment: breasts, flanks and tummy each checked separately", body)


def mummy_makeover_plan():
    body = female_figure()
    body += line("M282,176 L282,198", GOLD, 2.4) + line("M358,176 L358,198", GOLD, 2.4)
    body += line("M262,170 C272,180 292,180 302,170", GOLD, 2) + line("M338,170 C348,180 368,180 378,170", GOLD, 2)
    for x, y in [(274, 232), (276, 252), (274, 272), (366, 232), (364, 252), (366, 272)]:
        body += f'<circle cx="{x}" cy="{y}" r="3.2" fill="{GOLD}"/>'
    body += line("M248,350 C290,374 350,374 392,350", GOLD, 3)
    body += line("M320,200 L320,330", SOFT, 1.5, "4 6")
    body += label(14, 110, 270, 176, "BREAST LIFT", "Or implants if needed", "left")
    body += label(14, 236, 276, 252, "LIPOSUCTION", "Flanks and waist", "left")
    body += label(626, 300, 380, 356, "TUMMY TUCK", "Low scar, muscle repair", "right")
    return frame("Mummy makeover plan: breast lift, liposuction of the flanks and a tummy tuck", body)


def breast_analysis():
    body = female_chest()
    body += line("M214,290 L318,290 M214,284 L214,296 M318,284 L318,296", GOLD, 1.6)
    body += line("M270,234 L270,262", GOLD, 1.6, "3 4")
    body += line("M376,150 C390,190 392,230 380,256", GOLD, 2, "6 6")
    body = scaled(body)
    body += label(14, 300, 266, 290, "BREAST WIDTH", "Guides size range", "left", k=.8)
    body += label(14, 170, 270, 248, "NIPPLE TO FOLD", "Shows skin stretch", "left", k=.8)
    body += label(626, 150, 384, 200, "TISSUE COVER", "Pinch test of soft tissue", "right", k=.8)
    return frame("Breast analysis: breast width, nipple to fold distance and soft tissue cover", body)


def breast_augmentation_options():
    body = female_chest()
    body += '<ellipse cx="270" cy="222" rx="44" ry="36" fill="rgba(201,162,78,.22)" stroke="#C9A24E" stroke-width="2"/>'
    for x, y in [(352, 196), (366, 186), (382, 196), (396, 210), (356, 216), (372, 208), (388, 222), (366, 232), (350, 238), (382, 242), (398, 232)]:
        body += f'<circle cx="{x}" cy="{y}" r="3.2" fill="{GOLD}"/>'
    body += line("M250,272 C262,278 280,278 292,272", GOLD, 3)
    body = scaled(body)
    body += label(14, 130, 252, 204, "IMPLANT", "Set volume and shape", "left", k=.8)
    body += label(14, 290, 270, 276, "FOLD INCISION", "Hidden under the breast", "left", k=.8)
    body += label(626, 140, 396, 210, "FAT TRANSFER", "Your own fat, natural feel", "right", k=.8)
    return frame("Breast augmentation options: implant with a fold incision, or fat transfer", body)


def breast_implants_placement():
    body = female_chest()
    body += '<path d="M206,156 C240,140 290,140 318,170 L318,206 C292,186 246,186 210,200 Z" fill="rgba(251,248,243,.10)" stroke="rgba(251,248,243,.45)" stroke-width="1.5"/>'
    body += '<path d="M434,156 C400,140 350,140 322,170 L322,206 C348,186 394,186 430,200 Z" fill="rgba(251,248,243,.10)" stroke="rgba(251,248,243,.45)" stroke-width="1.5"/>'
    body += '<ellipse cx="270" cy="226" rx="42" ry="32" fill="rgba(201,162,78,.24)" stroke="#C9A24E" stroke-width="2"/>'
    body += '<ellipse cx="370" cy="214" rx="42" ry="34" fill="rgba(201,162,78,.14)" stroke="#C9A24E" stroke-width="2" stroke-dasharray="6 5"/>'
    body += '<path d="M434,156 C400,140 350,140 322,170 L322,206 C348,186 394,186 430,200 Z" fill="rgba(18,51,38,.55)"/>'
    body = scaled(body)
    body += label(14, 290, 262, 246, "OVER THE MUSCLE", "Sub-glandular", "left", k=.8)
    body += label(14, 120, 252, 166, "CHEST MUSCLE", "Pectoralis", "left", k=.8)
    body += label(626, 290, 386, 236, "UNDER THE MUSCLE", "Sub-muscular or dual plane", "right", k=.8)
    return frame("Breast implant placement: over the chest muscle on one side, under it on the other", body)


def face_profile(fat=True):
    chin = ("M352,214 C358,256 330,282 302,284 C294,286 292,288 292,292" if fat
            else "M352,214 C344,232 318,240 300,246 C292,250 290,270 290,290")
    return "".join([
        line("M300,0 C330,4 352,26 356,60 C358,80 354,92 362,110 C368,124 380,134 380,146 C380,154 370,156 366,160 C370,168 368,174 364,178 C368,186 366,194 360,198 C356,204 354,208 352,214"),
        line(chin),
        line("M292,290 C292,330 296,370 300,400"),
        line("M156,10 C126,80 136,160 180,206 C200,228 206,256 206,290 C206,330 202,370 200,400"),
        line("M226,200 C262,222 304,226 346,214", SOFT, 1.5),
        f'<ellipse cx="226" cy="128" rx="14" ry="24" fill="none" stroke="{SOFT}" stroke-width="1.6"/>',
    ])


def double_chin_assessment():
    body = face_profile(True)
    body += '<path d="M352,214 C358,256 330,282 302,284 C292,262 330,248 352,214 Z" fill="rgba(201,162,78,.30)"/>'
    body += line("M352,214 C344,232 318,240 300,246", GOLD, 1.6, "5 6")
    body += label(626, 262, 336, 262, "FAT UNDER CHIN", "Fullness below the jaw", "right")
    body += label(626, 120, 348, 214, "JAWLINE", "Original line, dashed", "right")
    body += label(14, 300, 294, 290, "SKIN TONE", "Firmness decides the option", "left")
    return frame("Double chin assessment: fat under the chin, the jawline and skin firmness", body)


def double_chin_treatment():
    body = face_profile(True)
    body += '<path d="M352,214 C358,256 330,282 302,284 C292,262 330,248 352,214 Z" fill="rgba(201,162,78,.18)"/>'
    for x, y in [(318, 262), (332, 254), (344, 242), (312, 274), (326, 270), (340, 260), (350, 248)]:
        body += f'<circle cx="{x}" cy="{y}" r="3" fill="{GOLD}"/>'
    body += line("M396,228 L364,242 M364,242 l10,-1 M364,242 l6,-8", GOLD, 1.6)
    body += line("M402,262 C392,276 374,284 356,280", GOLD, 1.6, "4 5")
    body += label(626, 180, 380, 236, "INJECTION GRID", "Small, evenly spaced points", "right")
    body += label(626, 290, 390, 274, "RF OR ULTRASOUND", "Heats and firms the area", "right")
    body += label(14, 300, 312, 274, "TREATMENT ZONE", "Under the chin only", "left")
    return frame("Double chin treatment: injection grid and energy-based tightening under the chin", body)



def text(x, y, t, size=13, fill=GOLD, anchor="middle", weight=600, spacing=1.6):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}" '
            f'letter-spacing="{spacing}" fill="{fill}" font-weight="{weight}">{t}</text>')


def prp_process():
    body = ""
    # 1 blood tube
    body += line("M136,110 L136,250 C136,266 172,266 172,250 L172,110", LINE)
    body += line("M128,110 L180,110", LINE)
    body += '<path d="M138,170 L170,170 L170,250 C170,262 138,262 138,250 Z" fill="rgba(160,40,40,.55)"/>'
    # 2 centrifuge
    body += f'<circle cx="320" cy="180" r="70" fill="rgba(251,248,243,.05)" stroke="{LINE}" stroke-width="2.5"/>'
    body += f'<circle cx="320" cy="180" r="10" fill="none" stroke="{LINE}" stroke-width="2"/>'
    for a in range(0, 360, 60):
        import math
        x, y = 320 + 44 * math.cos(math.radians(a)), 180 + 44 * math.sin(math.radians(a))
        body += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="7" ry="14" transform="rotate({a + 90} {x:.1f} {y:.1f})" fill="rgba(201,162,78,.35)" stroke="{GOLD}" stroke-width="1.5"/>'
    body += line("M250,110 C270,92 300,86 320,86 M392,140 C398,150 400,160 400,170", GOLD, 1.6, "4 6")
    # 3 separated tube
    body += line("M468,110 L468,250 C468,266 504,266 504,250 L504,110", LINE)
    body += line("M460,110 L512,110", LINE)
    body += '<path d="M470,130 L502,130 L502,196 L470,196 Z" fill="rgba(201,162,78,.55)"/>'
    body += '<path d="M470,200 L502,200 L502,250 C502,262 470,262 470,250 Z" fill="rgba(160,40,40,.55)"/>'
    # arrows
    body += line("M200,180 L236,180 M236,180 l-8,-6 M236,180 l-8,6", GOLD, 2)
    body += line("M404,180 L440,180 M440,180 l-8,-6 M440,180 l-8,6", GOLD, 2)
    # captions
    body += text(154, 300, "BLOOD SAMPLE") + text(154, 324, "Small draw from the arm", 11.5, MUTED, weight=400, spacing=0.3)
    body += text(320, 300, "SPUN IN CLINIC") + text(320, 324, "Separates the layers", 11.5, MUTED, weight=400, spacing=0.3)
    body += text(486, 300, "PLASMA READY") + text(486, 324, "Golden layer used for scalp", 11.5, MUTED, weight=400, spacing=0.3)
    return frame("PRP preparation: blood sample, spun in a centrifuge, golden plasma layer separated", body)


def scalp_top(thin_crown=True, thin_front=True):
    """Head seen from above, face pointing up."""
    parts = [
        '<path d="M320,40 C392,40 440,98 440,190 C440,282 392,350 320,350 C248,350 200,282 200,190 C200,98 248,40 320,40 Z" fill="rgba(251,248,243,.05)"/>',
        line("M320,40 C392,40 440,98 440,190 C440,282 392,350 320,350 C248,350 200,282 200,190 C200,98 248,40 320,40 Z"),
        text(320, 26, "FRONT", 10.5, MUTED, weight=500, spacing=2),
        line("M200,176 C188,178 186,208 200,212", LINE, 2.2),
        line("M440,176 C452,178 454,208 440,212", LINE, 2.2),
    ]
    # hair texture: short strokes
    import random
    rnd = random.Random(4)
    for _ in range(260):
        x, y = rnd.uniform(212, 428), rnd.uniform(56, 340)
        if ((x - 320) / 112) ** 2 + ((y - 195) / 150) ** 2 > 0.92:
            continue
        if thin_front and ((x - 320) / 70) ** 2 + ((y - 92) / 40) ** 2 < 1 and rnd.random() < .75:
            continue
        if thin_crown and ((x - 320) / 56) ** 2 + ((y - 250) / 50) ** 2 < 1 and rnd.random() < .8:
            continue
        parts.append(line(f"M{x:.0f},{y:.0f} l{rnd.uniform(-3, 3):.1f},{rnd.uniform(6, 9):.1f}", SOFT, 1.3))
    return "".join(parts)


def scalp_injection_map():
    body = scalp_top()
    body += '<ellipse cx="320" cy="92" rx="70" ry="40" fill="rgba(201,162,78,.12)" stroke="#C9A24E" stroke-width="1.5" stroke-dasharray="5 6"/>'
    body += '<ellipse cx="320" cy="250" rx="56" ry="50" fill="rgba(201,162,78,.12)" stroke="#C9A24E" stroke-width="1.5" stroke-dasharray="5 6"/>'
    for x in range(268, 380, 16):
        for y in (80, 100):
            body += f'<circle cx="{x}" cy="{y}" r="2.6" fill="{GOLD}"/>'
    for x in range(284, 364, 16):
        for y in (230, 250, 270):
            body += f'<circle cx="{x}" cy="{y}" r="2.6" fill="{GOLD}"/>'
    body += label(14, 80, 252, 92, "HAIRLINE", "Thinning temples and front", "left")
    body += label(626, 240, 376, 250, "CROWN", "Even grid of small injections", "right")
    body += label(14, 300, 300, 300, "SESSIONS", "Planned as a course", "left")
    return frame("Scalp seen from above with PRP injection points at the hairline and crown", body)


def scalp_assessment():
    body = scalp_top()
    body += line("M320,60 L320,330", GOLD, 2, "6 6")
    body += line("M312,170 L328,170 M312,166 L312,174 M328,166 L328,174", GOLD, 1.6)
    body += f'<circle cx="320" cy="250" r="54" fill="none" stroke="{GOLD}" stroke-width="2" stroke-dasharray="7 7"/>'
    body += f'<circle cx="388" cy="150" r="22" fill="rgba(201,162,78,.10)" stroke="{GOLD}" stroke-width="1.6"/>'
    body += label(14, 140, 316, 170, "PART WIDTH", "Wider part means thinning", "left")
    body += label(14, 290, 268, 262, "CROWN", "Density checked up close", "left")
    body += label(626, 110, 404, 136, "DERMOSCOPY", "Magnified follicle check", "right")
    return frame("Scalp assessment from above: part width, crown density and magnified follicle check", body)


def skin_layers(y0=150):
    return "".join([
        f'<rect x="60" y="{y0}" width="520" height="200" fill="rgba(251,248,243,.04)"/>',
        line(f"M60,{y0} L580,{y0}", LINE, 2.5),
        line(f"M60,{y0 + 70} L580,{y0 + 70}", SOFT, 1.4, "5 7"),
    ])


def follicle(x, top, depth, width, hair_w, bulb=True, active=True):
    col = GOLD if active else SOFT
    out = line(f"M{x - width},{top} C{x - width},{top + depth * .6} {x - width - 4},{top + depth} {x},{top + depth + 12} "
               f"C{x + width + 4},{top + depth} {x + width},{top + depth * .6} {x + width},{top}", LINE, 2)
    if bulb:
        out += f'<ellipse cx="{x}" cy="{top + depth}" rx="{width + 2}" ry="10" fill="rgba(201,162,78,.30)" stroke="{col}" stroke-width="1.6"/>'
    out += line(f"M{x},{top + depth - 8} L{x},{top - 110}", col, hair_w)
    return out


def follicle_cycle():
    body = skin_layers()
    body += follicle(180, 150, 150, 16, 5, True, True)
    body += follicle(320, 150, 90, 12, 2.4, True, False)
    body += follicle(460, 150, 150, 16, 5, True, True)
    body += line("M232,250 L268,250 M268,250 l-8,-6 M268,250 l-8,6", GOLD, 2)
    body += line("M372,250 L408,250 M408,250 l-8,-6 M408,250 l-8,6", GOLD, 2)
    body += text(180, 384, "GROWING") + text(320, 384, "RESTING") + text(460, 384, "REACTIVATED")
    body += text(320, 28, "GROWTH FACTORS SUPPORT RESTING FOLLICLES", 12, MUTED, weight=500, spacing=1.2)
    return frame("Hair follicle cycle: growing, resting and reactivated follicles under the scalp", body)


def follicle_miniaturisation():
    body = skin_layers()
    body += follicle(160, 150, 160, 18, 6, True, True)
    body += follicle(320, 150, 112, 12, 3.2, True, True)
    body += follicle(480, 150, 70, 8, 1.4, True, False)
    body += text(160, 384, "HEALTHY") + text(320, 384, "THINNING") + text(480, 384, "MINIATURISED")
    body += text(320, 28, "FINDING THE CAUSE EARLY PROTECTS FOLLICLES", 12, MUTED, weight=500, spacing=1.2)
    return frame("Hair follicle miniaturisation: healthy, thinning and miniaturised follicles", body)


def face_front():
    return "".join([
        '<path d="M320,30 C400,30 446,92 446,176 C446,262 398,340 346,362 C330,368 310,368 294,362 C242,340 194,262 194,176 C194,92 240,30 320,30 Z" fill="rgba(251,248,243,.05)"/>',
        line("M320,30 C400,30 446,92 446,176 C446,262 398,340 346,362 C330,368 310,368 294,362 C242,340 194,262 194,176 C194,92 240,30 320,30 Z"),
        line("M246,148 C262,136 288,134 302,142", LINE, 2.2), line("M394,148 C378,136 352,134 338,142", LINE, 2.2),
        line("M252,176 C264,166 284,166 296,176 C284,184 264,184 252,176 Z", LINE, 2),
        line("M344,176 C356,166 376,166 388,176 C376,184 356,184 344,176 Z", LINE, 2),
        line("M318,182 C316,214 306,236 300,248 C310,256 330,256 340,248", LINE, 2),
        line("M290,290 C306,282 334,282 350,290 C334,302 306,302 290,290 Z", LINE, 2),
    ])


def face_lines():
    body = face_front()
    for y in (78, 92, 106):
        body += line(f"M262,{y} C296,{y - 6} 344,{y - 6} 378,{y}", GOLD, 1.8)
    body += line("M310,128 L308,150 M330,128 L332,150", GOLD, 1.8)
    for side in (-1, 1):
        bx = 320 + side * 82
        body += line(f"M{bx},{170} l{side * 18},-8 M{bx},{178} l{side * 20},0 M{bx},{186} l{side * 18},8", GOLD, 1.8)
    body = scaled(body, .86)
    body += text(320, 388, "CHECKED AT REST AND WHILE MOVING", 11.5, MUTED, weight=500, spacing=1.2)
    body += label(14, 70, 262, 92, "FOREHEAD LINES", "Raised brows", "left", k=.86)
    body += label(14, 230, 310, 140, "FROWN LINES", "Between the brows", "left", k=.86)
    body += label(626, 150, 418, 178, "CROW'S FEET", "Smile lines at the eyes", "right", k=.86)
    return frame("Expression lines checked on the face: forehead, frown lines and crow's feet", body)


def face_treatment_map():
    body = face_front()
    body += line("M320,40 L320,360", SOFT, 1.2, "4 6")
    for x, y in [(270, 84), (292, 78), (312, 132), (238, 172), (244, 186), (282, 98)]:
        body += f'<circle cx="{x}" cy="{y}" r="4" fill="{GOLD}"/>'
    body += '<ellipse cx="392" cy="222" rx="28" ry="18" fill="rgba(201,162,78,.28)" stroke="#C9A24E" stroke-width="1.5"/>'
    body += '<path d="M344,240 C352,262 354,276 350,290" stroke="#C9A24E" stroke-width="6" stroke-opacity=".45" fill="none" stroke-linecap="round"/>'
    body += '<path d="M322,284 C336,282 346,286 350,290 C340,300 326,302 322,300 Z" fill="rgba(201,162,78,.35)"/>'
    body = scaled(body, .86)
    body += label(14, 70, 270, 84, "BOTOX POINTS", "Relaxes moving lines", "left", k=.86)
    body += label(14, 260, 244, 186, "CROW'S FEET", "Tiny doses at the eyes", "left", k=.86)
    body += label(626, 150, 404, 214, "FILLER: CHEEKS", "Restores lost volume", "right", k=.86)
    body += label(626, 330, 350, 270, "FILLER: FOLDS, LIPS", "Shape and support", "right", k=.86)
    return frame("Treatment map: Botox points on one side of the face, filler areas on the other", body)



def hairline_design():
    body = face_front()
    body += line("M232,96 C250,62 286,50 320,50 C354,50 390,62 408,96", GOLD, 2.6, "8 6")
    body += line("M236,112 C232,96 240,84 252,78 M404,112 C408,96 400,84 388,78", GOLD, 1.8)
    for x, y in [(262, 72), (284, 60), (304, 54), (336, 54), (356, 60), (378, 72)]:
        body += f'<circle cx="{x}" cy="{y}" r="3" fill="{GOLD}"/>'
    body += line("M320,50 L320,176", SOFT, 1.2, "4 6")
    body = scaled(body, .86)
    body += label(14, 70, 262, 72, "NEW HAIRLINE", "Drawn to suit your face", "left", k=.86)
    body += label(626, 140, 404, 108, "TEMPLES", "Soft, natural corners", "right", k=.86)
    body += label(14, 290, 320, 176, "FACIAL THIRDS", "Keeps proportions balanced", "left", k=.86)
    return frame("Hairline design drawn on the forehead: new hairline, temple points and facial proportions", body)


def nose_balance():
    body = face_front()
    for y in (56, 140, 250, 362):
        body += line(f"M180,{y} L460,{y}", GOLD, 1.4, "6 7")
    body += line("M296,160 L296,262 M344,160 L344,262", GOLD, 1.6)
    body += line("M300,248 L340,248 M300,248 l6,-4 M300,248 l6,4 M340,248 l-6,-4 M340,248 l-6,4", GOLD, 1.4)
    body = scaled(body, .86)
    body += label(14, 70, 190, 140, "FACIAL THIRDS", "Forehead, nose, lower face", "left", k=.86)
    body += label(626, 150, 344, 200, "NOSE WIDTH", "Matched to eye spacing", "right", k=.86)
    body += label(14, 290, 300, 290, "LIPS AND CHIN", "Balanced with the nose", "left", k=.86)
    return frame("Rhinoplasty facial balance: facial thirds, nose width and balance with the lips and chin", body)


FIGURES = {
    "tummy-tuck-assessment": tummy_tuck_assessment,
    "tummy-tuck-plan": tummy_tuck_plan,
    "mummy-makeover-areas": mummy_makeover_areas,
    "mummy-makeover-plan": mummy_makeover_plan,
    "breast-analysis": breast_analysis,
    "breast-augmentation-options": breast_augmentation_options,
    "breast-implants-placement": breast_implants_placement,
    "double-chin-assessment": double_chin_assessment,
    "double-chin-treatment": double_chin_treatment,
    "prp-process": prp_process,
    "scalp-injection-map": scalp_injection_map,
    "scalp-assessment": scalp_assessment,
    "follicle-cycle": follicle_cycle,
    "follicle-miniaturisation": follicle_miniaturisation,
    "face-lines": face_lines,
    "face-treatment-map": face_treatment_map,
    "hairline-design": hairline_design,
    "nose-balance": nose_balance,
}

if __name__ == "__main__":
    for name, draw in FIGURES.items():
        path = OUT / f"detail-{name}.svg"
        path.write_text(draw())
        print("wrote", path.relative_to(OUT.parent))
