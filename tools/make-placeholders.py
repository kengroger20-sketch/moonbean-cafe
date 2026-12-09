#!/usr/bin/env python3
"""สร้างภาพ Placeholder (SVG) ของเมนู แกลเลอรี และ Hero
วิธีใช้: python3 tools/make-placeholders.py
ภาพจริงที่วางไว้ (.webp/.jpg) จะถูกใช้แทนภาพเหล่านี้อัตโนมัติ ไม่ต้องรันสคริปต์นี้ซ้ำ
"""
import math, os, random

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "images")
W, H = 800, 1000

# ---------- ส่วนประกอบพื้นฐาน ----------
DEFS = """<defs>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="16"/></filter>
<filter id="sh2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="7"/></filter>
<radialGradient id="cer" cx="40%" cy="35%" r="75%"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E6DDCE"/></radialGradient>
<radialGradient id="vig" cx="50%" cy="48%" r="75%"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#2A1B10" stop-opacity="0.38"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9B25E"/><stop offset="1" stop-color="#B8742E"/></linearGradient>
<linearGradient id="gloss" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0.55"/><stop offset="0.35" stop-color="#fff" stop-opacity="0"/></linearGradient>
</defs>"""


def svg(body, w=W, h=H, vignette=True, z=None):
    if z and "<!--P-->" in body:
        bg, prod = body.split("<!--P-->", 1)
        k, cx, cy, tx, ty = z
        body = bg + f'<g transform="translate({tx} {ty}) scale({k}) translate({-cx} {-cy})">{prod}</g>'
    v = f'<rect width="{w}" height="{h}" fill="url(#vig)"/>' if vignette else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'{DEFS}{body}{v}</svg>\n')


def wood(r, w=W, h=H, y0=0, base=None):
    base = base or r.choice(["#E3D1B2", "#DCC8A6", "#E8D9BE", "#D6C09B"])
    s = f'<rect y="{y0}" width="{w}" height="{h-y0}" fill="{base}"/>'
    s += f'<rect y="{y0}" width="{w}" height="{h-y0}" fill="url(#gloss)" opacity="0.5"/>'
    for _ in range(16):
        y = r.uniform(y0, h)
        c1 = r.uniform(-30, 30)
        op = r.uniform(0.04, 0.12)
        s += (f'<path d="M-20 {y:.0f} C {w*0.3:.0f} {y+c1:.0f}, {w*0.65:.0f} {y-c1:.0f}, {w+20} {y+c1/2:.0f}" '
              f'stroke="#6B4A2B" stroke-opacity="{op:.2f}" stroke-width="{r.uniform(1,4):.1f}" fill="none"/>')
    return s


def wall_table(r, horizon=620):
    s = '<defs><linearGradient id="wl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7F1E6"/><stop offset="1" stop-color="#E9DDC8"/></linearGradient></defs>'
    s += f'<rect width="{W}" height="{horizon}" fill="url(#wl)"/>'
    s += wood(r, W, H, horizon)
    s += f'<rect y="{horizon-6}" width="{W}" height="12" fill="#000" opacity="0.08"/>'
    # ของตกแต่งหลังฉาก: ต้นไม้เล็ก ๆ
    px = r.choice([90, 700])
    s += (f'<ellipse cx="{px}" cy="{horizon-10}" rx="46" ry="10" fill="#000" opacity="0.1"/>'
          f'<path d="M{px-34} {horizon-10} L{px-26} {horizon-90} H{px+26} L{px+34} {horizon-10} Z" fill="#C9AE8A"/>')
    for i in range(7):
        a = -70 + i * 23
        s += (f'<ellipse cx="{px + math.sin(math.radians(a))*34:.0f}" cy="{horizon-130-math.cos(math.radians(a))*28:.0f}" rx="16" ry="44" '
              f'transform="rotate({a} {px + math.sin(math.radians(a))*34:.0f} {horizon-130-math.cos(math.radians(a))*28:.0f})" fill="{r.choice(["#8B9270","#7D8563","#9AA17E"])}"/>')
    return s


def bean(x, y, rot, s=1.0):
    return (f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f}) scale({s})">'
            f'<ellipse rx="17" ry="25" fill="#3A2417"/><ellipse rx="17" ry="25" fill="url(#gloss)" opacity="0.5"/>'
            f'<path d="M0 -22 C-9 -8 9 8 0 22" stroke="#1E110A" stroke-width="3" fill="none"/></g>')


def props(r, cx=400, cy=500, keep=330, n=9):
    """โรยเมล็ดกาแฟ ใบไม้ และผ้ารองตรงมุมภาพ ไม่ให้ทับตัวสินค้า"""
    s = ""
    for _ in range(n):
        for _try in range(20):
            x, y = r.uniform(30, W - 30), r.uniform(30, H - 30)
            if math.hypot(x - cx, y - cy) > keep:
                s += bean(x, y, r.uniform(0, 180), r.uniform(0.7, 1.1))
                break
    x, y = r.choice([(70, 90), (730, 920), (730, 90), (70, 920)])
    ang = r.uniform(-35, 35)
    s += f'<g transform="translate({x} {y}) rotate({ang:.0f})">'
    for i in range(5):
        s += (f'<ellipse cx="{i*18-36}" cy="{-abs(i-2)*10}" rx="12" ry="34" transform="rotate({(i-2)*22} {i*18-36} {-abs(i-2)*10})" '
              f'fill="{r.choice(["#8B9270","#7D8563","#9AA17E"])}"/>')
    s += '<path d="M-40 40 L0 -10" stroke="#6D7455" stroke-width="3"/></g>'
    return s


def napkin(x, y, w, h, rot):
    s = f'<g transform="translate({x} {y}) rotate({rot})">'
    s += f'<rect x="3" y="6" width="{w}" height="{h}" rx="6" fill="#000" opacity="0.18" filter="url(#sh2)"/>'
    s += f'<rect width="{w}" height="{h}" rx="6" fill="#F3EBDD"/>'
    for i in range(1, 8):
        s += f'<line x1="{i*w/8:.0f}" y1="0" x2="{i*w/8:.0f}" y2="{h}" stroke="#684A37" stroke-opacity="0.18" stroke-width="2"/>'
    s += f'<line x1="0" y1="{h*0.5:.0f}" x2="{w}" y2="{h*0.5:.0f}" stroke="#684A37" stroke-opacity="0.18" stroke-width="2"/></g>'
    return s


def shadow(cx, cy, rx, ry, op=0.32, dx=14, dy=22):
    return f'<ellipse cx="{cx+dx}" cy="{cy+dy}" rx="{rx}" ry="{ry}" fill="#2A1B10" opacity="{op}" filter="url(#sh)"/>'


def heart(cx, cy, s, fill):
    return (f'<path d="M{cx} {cy+0.95*s:.0f} C{cx-1.5*s:.0f} {cy+0.2*s:.0f} {cx-1.15*s:.0f} {cy-0.95*s:.0f} {cx} {cy-0.35*s:.0f} '
            f'C{cx+1.15*s:.0f} {cy-0.95*s:.0f} {cx+1.5*s:.0f} {cy+0.2*s:.0f} {cx} {cy+0.95*s:.0f} Z" fill="{fill}"/>')


def spoon(x, y, rot):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><ellipse cx="4" cy="6" rx="22" ry="34" fill="#000" opacity="0.2" filter="url(#sh2)"/>'
            f'<ellipse rx="20" ry="30" fill="#D9D9D6"/><ellipse rx="14" ry="23" fill="#EDEDEA"/>'
            f'<rect x="-6" y="28" width="12" height="130" rx="6" fill="#D9D9D6"/></g>')


# ---------- กาแฟแก้วมองจากด้านบน ----------
def cup_topdown(r, coffee, crema, art="none", cup_r=175, saucer_r=265, handle="right", biscuit=False, seed_extra=""):
    cx, cy = 400, 500
    s = wood(r) + props(r, keep=saucer_r + 60) + napkin(r.choice([40, 560]), r.choice([760, 40]), 220, 150, r.uniform(-18, 18))
    s += shadow(cx, cy, saucer_r, saucer_r)
    s += f'<circle cx="{cx}" cy="{cy}" r="{saucer_r}" fill="url(#cer)" stroke="#D3C8B6" stroke-width="3"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{saucer_r-34}" fill="none" stroke="#D9D0C0" stroke-width="3"/>'
    hx = cx + (cup_r + 18 if handle == "right" else -(cup_r + 18))
    if handle:
        s += f'<ellipse cx="{hx}" cy="{cy}" rx="52" ry="34" fill="none" stroke="#F2EEE6" stroke-width="26"/>'
        s += f'<ellipse cx="{hx}" cy="{cy}" rx="52" ry="34" fill="none" stroke="#CFC5B3" stroke-width="2"/>'
    s += f'<circle cx="{cx+10}" cy="{cy+14}" r="{cup_r}" fill="#000" opacity="0.18" filter="url(#sh2)"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{cup_r}" fill="url(#cer)" stroke="#D3C8B6" stroke-width="3"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{cup_r-16}" fill="#E9E1D3"/>'
    ir = cup_r - 28
    s += (f'<defs><radialGradient id="cf" cx="45%" cy="40%" r="70%"><stop offset="0" stop-color="{crema}"/>'
          f'<stop offset="1" stop-color="{coffee}"/></radialGradient></defs>')
    s += f'<circle cx="{cx}" cy="{cy}" r="{ir}" fill="url(#cf)"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{ir-4}" fill="none" stroke="{crema}" stroke-opacity="0.55" stroke-width="6"/>'
    if art == "heart":
        s += heart(cx, cy - 6, ir * 0.62, "#FBF1DF")
        s += heart(cx, cy + 6, ir * 0.40, coffee).replace('fill="' + coffee + '"', f'fill="{coffee}" opacity="0.55"')
        s += heart(cx, cy + 14, ir * 0.22, "#FBF1DF")
    elif art == "rosetta":
        for i in range(7):
            y = cy - ir * 0.55 + i * ir * 0.17
            w = ir * (0.62 - abs(i - 2.5) * 0.09)
            s += f'<ellipse cx="{cx}" cy="{y:.0f}" rx="{w:.0f}" ry="{ir*0.09:.0f}" fill="#FBF1DF"/>'
        s += f'<path d="M{cx} {cy-ir*0.62:.0f} V{cy+ir*0.62:.0f}" stroke="{coffee}" stroke-width="4" stroke-opacity="0.6"/>'
    elif art == "foam":
        s += f'<circle cx="{cx}" cy="{cy}" r="{ir-20}" fill="#F6EAD3"/>'
        s += f'<circle cx="{cx}" cy="{cy}" r="{ir-20}" fill="url(#gloss)" opacity="0.4"/>'
        for _ in range(140):
            a, d = r.uniform(0, 6.28), r.uniform(0, ir - 28) ** 1
            s += f'<circle cx="{cx+math.cos(a)*d:.0f}" cy="{cy+math.sin(a)*d:.0f}" r="{r.uniform(1.2,3.2):.1f}" fill="#7A4B2B" opacity="{r.uniform(0.35,0.8):.2f}"/>'
    else:
        s += f'<path d="M{cx-ir*0.6:.0f} {cy-ir*0.35:.0f} A{ir*0.7:.0f} {ir*0.7:.0f} 0 0 1 {cx+ir*0.25:.0f} {cy-ir*0.65:.0f}" stroke="#fff" stroke-opacity="0.28" stroke-width="10" fill="none" stroke-linecap="round"/>'
    s += spoon(cx - saucer_r + 70, cy + saucer_r - 110, 55)
    if biscuit:
        s += (f'<g transform="translate({cx+saucer_r-110} {cy+saucer_r-80}) rotate(-24)"><rect x="3" y="6" width="96" height="46" rx="8" fill="#000" opacity="0.2" filter="url(#sh2)"/>'
              f'<rect width="96" height="46" rx="8" fill="#C98F4C"/><rect width="96" height="46" rx="8" fill="url(#gloss)" opacity="0.5"/>'
              + "".join(f'<circle cx="{r.uniform(10,86):.0f}" cy="{r.uniform(8,38):.0f}" r="3.4" fill="#5B3A22"/>' for _ in range(7)) + '</g>')
    return svg(s)


# ---------- แก้วเครื่องดื่มมองด้านข้าง ----------
GLASS = "M250 250 L282 790 Q285 812 310 812 L490 812 Q515 812 518 790 L550 250 Z"


def glass_drink(r, layers, top="none", straw="#C9B28A", garnish="none", ice=True, bubbles=False):
    s = wall_table(r)
    s += f'<ellipse cx="415" cy="818" rx="190" ry="34" fill="#2A1B10" opacity="0.3" filter="url(#sh)"/>'
    s += f'<clipPath id="gc"><path d="{GLASS}"/></clipPath><g clip-path="url(#gc)">'
    s += '<rect x="240" y="250" width="320" height="570" fill="#FFFFFF" opacity="0.12"/>'
    y = 812
    top_y = 330 if top in ("whip", "cloud") else 300
    total = y - top_y
    for color, frac in layers:
        h = total * frac
        s += f'<rect x="240" y="{y-h:.0f}" width="320" height="{h+2:.0f}" fill="{color}"/>'
        y -= h
    # ไล่สีระหว่างชั้น
    s += f'<rect x="240" y="{top_y}" width="320" height="{total:.0f}" fill="url(#gloss)" opacity="0.35"/>'
    if bubbles:
        for _ in range(34):
            s += f'<circle cx="{r.uniform(290,510):.0f}" cy="{r.uniform(top_y+10,790):.0f}" r="{r.uniform(2,6):.1f}" fill="#fff" opacity="0.5"/>'
    if ice:
        for _ in range(7):
            x, yy, a = r.uniform(280, 490), r.uniform(top_y + 10, top_y + total * 0.7), r.uniform(-30, 30)
            s += (f'<g transform="translate({x:.0f} {yy:.0f}) rotate({a:.0f})"><rect x="-34" y="-34" width="68" height="68" rx="12" fill="#fff" opacity="0.30"/>'
                  f'<rect x="-34" y="-34" width="68" height="68" rx="12" fill="none" stroke="#fff" stroke-opacity="0.75" stroke-width="3"/>'
                  f'<path d="M-22 -20 L-8 -26" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0.8"/></g>')
    s += '</g>'
    # หลอด
    s += f'<line x1="430" y1="790" x2="492" y2="130" stroke="#000" stroke-opacity="0.15" stroke-width="26" stroke-linecap="round" filter="url(#sh2)"/>'
    s += f'<line x1="430" y1="790" x2="492" y2="130" stroke="{straw}" stroke-width="22" stroke-linecap="round"/>'
    s += f'<line x1="426" y1="790" x2="488" y2="130" stroke="#fff" stroke-opacity="0.35" stroke-width="5" stroke-linecap="round"/>'
    # ท็อปปิ้ง
    if top == "whip":
        s += '<g>' + "".join(f'<ellipse cx="{400+dx}" cy="{ty}" rx="{rx}" ry="{ry}" fill="#FFF7EA" stroke="#EADBC3" stroke-width="3"/>'
                             for dx, ty, rx, ry in [(0, 262, 150, 42), (0, 220, 118, 36), (0, 184, 82, 32), (0, 154, 46, 26)]) + '</g>'
        s += '<path d="M330 214 q50 -22 100 0 M355 178 q40 -16 80 0" stroke="#7A4B2B" stroke-width="7" fill="none" stroke-linecap="round" opacity="0.8"/>'
    elif top == "cloud":
        s += ''.join(f'<ellipse cx="{400+dx}" cy="{ty}" rx="{rx}" ry="{ry}" fill="#FFF8EC" stroke="#EADBC3" stroke-width="3"/>'
                     for dx, ty, rx, ry in [(0, 285, 158, 44), (-40, 250, 90, 38), (46, 246, 86, 36)])
        s += '<path d="M300 258 q40 -26 76 -6 q40 20 88 -10" stroke="#A8662A" stroke-width="9" fill="none" stroke-linecap="round"/>'
    elif top == "foam":
        s += f'<rect x="258" y="300" width="284" height="26" rx="12" fill="#F6EAD3" opacity="0.95"/>'
    elif top in ("matcha", "cocoa"):
        c = "#7A9A4A" if top == "matcha" else "#4A2A1A"
        for _ in range(60):
            s += f'<circle cx="{r.uniform(268,532):.0f}" cy="{r.uniform(296,312):.0f}" r="{r.uniform(1.5,3.4):.1f}" fill="{c}" opacity="0.8"/>'
    # ของตกแต่งขอบแก้ว
    if garnish == "orange":
        s += ('<g transform="translate(548 262) rotate(-14)"><circle r="62" fill="#F4A22B"/><circle r="52" fill="#FBC15C"/>'
              + "".join(f'<path d="M0 0 L{math.cos(math.radians(a))*50:.0f} {math.sin(math.radians(a))*50:.0f}" stroke="#F4A22B" stroke-width="4"/>' for a in range(0, 360, 45))
              + '<path d="M-62 0 H-20" stroke="#F4A22B" stroke-width="2"/></g>')
    elif garnish == "mint":
        s += ''.join(f'<ellipse cx="{400+dx}" cy="{266+dy}" rx="20" ry="32" transform="rotate({a} {400+dx} {266+dy})" fill="#7FA05A" stroke="#5E7B3F" stroke-width="2"/>'
                     for dx, dy, a in [(-70, -34, -40), (-40, -52, -15), (-100, -8, -62)])
    elif garnish == "peach":
        s += '<g transform="translate(552 270) rotate(20)"><path d="M0 -58 A58 58 0 1 1 -1 -58 Z" fill="#F7A27C"/><path d="M0 -46 A46 46 0 1 1 -1 -46 Z" fill="#FBC9A4"/><ellipse cy="-12" rx="12" ry="18" fill="#B25C3A"/></g>'
    elif garnish == "coconut":
        s += ''.join(f'<path d="M{540+dx} {276+dy} q-26 -52 -64 -30 q22 44 64 30z" fill="#FBF6EC" stroke="#E4D8C0" stroke-width="2"/>' for dx, dy in [(0, 0), (-70, 8)])
    # ไฮไลต์แก้ว
    s += f'<path d="{GLASS}" fill="none" stroke="#fff" stroke-opacity="0.75" stroke-width="6"/>'
    s += '<path d="M272 280 L296 770" stroke="#fff" stroke-opacity="0.55" stroke-width="12" stroke-linecap="round"/>'
    s += '<path d="M526 300 L508 520" stroke="#fff" stroke-opacity="0.3" stroke-width="7" stroke-linecap="round"/>'
    s += napkin(520, 870, 200, 120, 8) if r.random() < 0.5 else ""
    return svg(s)


# ---------- เบเกอรี ----------
def croissant(r, almond=False):
    s = wood(r, base="#E6D8BE") + props(r, keep=320)
    s += f'<g transform="rotate(-8 400 500)"><rect x="110" y="190" width="580" height="620" rx="18" fill="#000" opacity="0.2" filter="url(#sh)"/>'
    s += '<rect x="100" y="180" width="600" height="640" rx="14" fill="#F4ECD9"/><rect x="100" y="180" width="600" height="640" rx="14" fill="none" stroke="#D8C8A6" stroke-width="3"/></g>'
    s += "<!--P-->" + shadow(400, 520, 210, 70, 0.22, 14, 36)
    segs = 9
    for i in range(segs):
        t = i / (segs - 1)
        a = math.radians(200 + t * 140)
        x, y = 400 + math.cos(a) * 190, 540 + math.sin(a) * 120
        scale = 0.55 + 0.75 * math.sin(math.pi * t)
        rot = math.degrees(a) + 90
        col = "url(#gold)"
        s += (f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f})">'
              f'<ellipse rx="{86*scale:.0f}" ry="{50*scale:.0f}" fill="#7A4A1D" opacity="0.35" transform="translate(5 8)"/>'
              f'<ellipse rx="{86*scale:.0f}" ry="{50*scale:.0f}" fill="{col}"/>'
              f'<path d="M{-70*scale:.0f} {-8*scale:.0f} Q0 {-34*scale:.0f} {70*scale:.0f} {-8*scale:.0f}" stroke="#8B5421" stroke-width="5" fill="none" opacity="0.7"/>'
              f'<path d="M{-56*scale:.0f} {16*scale:.0f} Q0 {-6*scale:.0f} {56*scale:.0f} {16*scale:.0f}" stroke="#8B5421" stroke-width="4" fill="none" opacity="0.6"/>'
              f'<ellipse cx="{-14*scale:.0f}" cy="{-24*scale:.0f}" rx="{36*scale:.0f}" ry="{9*scale:.0f}" fill="#FFE2A8" opacity="0.55"/></g>')
    if almond:
        for _ in range(46):
            t = r.uniform(0.05, 0.95)
            a = math.radians(200 + t * 140)
            x, y = 400 + math.cos(a) * 190 + r.uniform(-45, 45), 540 + math.sin(a) * 120 + r.uniform(-30, 30)
            s += f'<path d="M{x:.0f} {y:.0f} q12 -22 30 -8 q-6 20 -30 8z" transform="rotate({r.uniform(0,360):.0f} {x:.0f} {y:.0f})" fill="#F3DDB0" stroke="#C7A065" stroke-width="1.5"/>'
        for _ in range(110):
            t = r.uniform(0, 1)
            a = math.radians(200 + t * 140)
            s += f'<circle cx="{400+math.cos(a)*190+r.uniform(-60,60):.0f}" cy="{540+math.sin(a)*120+r.uniform(-40,40):.0f}" r="{r.uniform(1.5,3.5):.1f}" fill="#fff" opacity="0.85"/>'
    return svg(s, z=(1.5, 400, 530, 400, 520))


def scone(r):
    s = wood(r, base="#E8DAC0") + props(r, keep=330)
    s += shadow(400, 500, 285, 285)
    s += '<circle cx="400" cy="500" r="285" fill="url(#cer)" stroke="#D3C8B6" stroke-width="3"/><circle cx="400" cy="500" r="248" fill="none" stroke="#DDD3C2" stroke-width="3"/>'
    for (x, y, rot) in [(300, 470, -12), (500, 560, 20)]:
        s += (f'<g transform="translate({x} {y}) rotate({rot})"><ellipse cx="8" cy="12" rx="118" ry="104" fill="#000" opacity="0.2" filter="url(#sh2)"/>'
              f'<ellipse rx="118" ry="104" fill="url(#gold)"/><ellipse rx="100" ry="86" fill="#E9B766"/>'
              f'<ellipse cx="-14" cy="-22" rx="56" ry="24" fill="#FFE3AE" opacity="0.55"/>'
              + "".join(f'<circle cx="{r.uniform(-80,80):.0f}" cy="{r.uniform(-60,60):.0f}" r="{r.uniform(2,5):.1f}" fill="#B8742E" opacity="0.6"/>' for _ in range(16)) + '</g>')
    s += '<g transform="translate(560 360)"><circle cx="6" cy="8" r="62" fill="#000" opacity="0.2" filter="url(#sh2)"/><circle r="62" fill="url(#cer)" stroke="#D3C8B6" stroke-width="3"/><circle r="44" fill="#B3263B"/><circle r="44" fill="url(#gloss)" opacity="0.5"/>' \
         '<ellipse cx="-12" cy="-14" rx="14" ry="8" fill="#fff" opacity="0.5"/></g>'
    s += '<g transform="translate(250 650)"><ellipse cx="6" cy="8" rx="72" ry="50" fill="#000" opacity="0.2" filter="url(#sh2)"/><ellipse rx="72" ry="50" fill="#FFF8EC" stroke="#EADBC3" stroke-width="3"/><ellipse cx="0" cy="-8" rx="40" ry="22" fill="#FFFDF7"/></g>'
    return svg(s)


def muffin(r):
    s = wall_table(r) + "<!--P-->"
    s += shadow(400, 760, 240, 40, 0.32, 10, 20)
    s += '<rect x="130" y="760" width="540" height="36" rx="14" fill="#B58A58"/><rect x="130" y="760" width="540" height="12" rx="6" fill="#D2A875"/>'
    s += '<path d="M268 520 L300 770 H500 L532 520 Z" fill="#EBDDBD" stroke="#CDB98D" stroke-width="3"/>'
    s += "".join(f'<path d="M{268+i*32+(i*3):.0f} 520 L{300+i*25:.0f} 770" stroke="#CDB98D" stroke-width="3"/>' for i in range(1, 8))
    s += '<path d="M238 540 C230 400 300 340 400 338 C500 340 570 400 562 540 Q400 580 238 540Z" fill="url(#gold)"/>'
    s += '<path d="M238 540 C230 400 300 340 400 338 C500 340 570 400 562 540 Q400 580 238 540Z" fill="none" stroke="#8B5421" stroke-width="3" opacity="0.6"/>'
    s += '<path d="M300 400 Q330 380 360 392 M420 372 Q452 366 478 392 M350 440 Q400 424 450 450" stroke="#8B5421" stroke-width="4" fill="none" opacity="0.6"/>'
    for _ in range(46):
        s += f'<circle cx="{r.uniform(262,540):.0f}" cy="{r.uniform(360,530):.0f}" r="{r.uniform(1.4,3.2):.1f}" fill="#FFF3D6" opacity="0.75"/>'
    for x, y in [(310, 440), (380, 400), (450, 430), (505, 480), (350, 490), (420, 500), (290, 505)]:
        s += (f'<circle cx="{x}" cy="{y}" r="22" fill="#3A3F7C"/><circle cx="{x}" cy="{y}" r="22" fill="url(#gloss)" opacity="0.6"/>'
              f'<circle cx="{x}" cy="{y-4}" r="6" fill="#262A5C"/>')
    return svg(s, z=(1.3, 400, 580, 400, 600))


# ---------- ของหวาน ----------
def plate_side(r, with_wall=True):
    s = (wall_table(r, 560) if with_wall else wood(r)) + "<!--P-->"
    s += '<ellipse cx="420" cy="770" rx="320" ry="64" fill="#2A1B10" opacity="0.3" filter="url(#sh)"/>'
    s += '<ellipse cx="400" cy="740" rx="320" ry="74" fill="url(#cer)" stroke="#D3C8B6" stroke-width="3"/><ellipse cx="400" cy="738" rx="250" ry="52" fill="#EFE8DC"/>'
    return s


def cheesecake(r):
    s = plate_side(r)
    s += '<polygon points="270,520 540,520 600,440 330,440" fill="#FBEFD0"/>'                            # หน้าบน
    s += '<polygon points="270,520 540,520 540,720 270,720" fill="#F2DFB1"/>'                            # หน้าข้าง
    s += '<polygon points="540,520 600,440 600,640 540,720" fill="#E6CF9B"/>'
    s += '<rect x="270" y="652" width="270" height="68" fill="#A9743F"/><polygon points="540,652 600,576 600,640 540,720" fill="#8D5E31"/>'
    s += "".join(f'<circle cx="{r.uniform(280,530):.0f}" cy="{r.uniform(662,712):.0f}" r="{r.uniform(2,5):.1f}" fill="#6B4423" opacity="0.7"/>' for _ in range(22))
    s += '<path d="M290 520 C300 560 330 590 345 540 C360 600 400 600 410 530 C420 570 470 590 480 524 C490 560 520 566 540 520 L600 440 C560 470 520 462 470 450 Q400 470 330 440 Z" fill="#8C1F3E" opacity="0.95"/>'
    s += '<polygon points="330,440 600,440 580,470 350,470" fill="#8C1F3E" opacity="0.0"/>'
    for x, y in [(400, 452), (470, 440), (350, 460)]:
        s += f'<circle cx="{x}" cy="{y}" r="24" fill="#5E1A4A"/><circle cx="{x}" cy="{y}" r="24" fill="url(#gloss)" opacity="0.7"/><circle cx="{x-5}" cy="{y-8}" r="5" fill="#fff" opacity="0.6"/>'
    s += '<g transform="translate(560 410) rotate(30)"><ellipse rx="16" ry="34" fill="#7FA05A"/><path d="M0 -30 V30" stroke="#5E7B3F" stroke-width="2"/></g>'
    return svg(s, z=(1.35, 440, 600, 400, 640))


def brownie(r):
    s = plate_side(r)
    s += '<g transform="translate(300 590)"><polygon points="0,0 250,0 300,-60 50,-60" fill="#4B2A19"/><polygon points="0,0 250,0 250,150 0,150" fill="#3A1E12"/><polygon points="250,0 300,-60 300,90 250,150" fill="#2D170D"/>'
    s += '<path d="M24 -6 L96 -32 L150 -16 L232 -44" stroke="#7A4B2B" stroke-width="4" fill="none" opacity="0.8"/>'
    s += "".join(f'<circle cx="{r.uniform(40,260):.0f}" cy="{r.uniform(-52,-6):.0f}" r="{r.uniform(1.5,3):.1f}" fill="#fff" opacity="0.8"/>' for _ in range(28))
    s += '<path d="M60 -20 q30 -30 60 0 q-30 24 -60 0z M180 -26 q26 -22 52 0 q-26 20 -52 0z" fill="#B98456" stroke="#8A5A30" stroke-width="2"/>'
    s += '<path d="M0 70 H250" stroke="#2A140B" stroke-width="3" opacity="0.6"/></g>'
    s += '<g transform="translate(600 730)"><circle r="28" fill="#B3263B"/><circle r="28" fill="url(#gloss)" opacity="0.7"/><circle cx="-8" cy="-10" r="6" fill="#fff" opacity="0.55"/></g>'
    return svg(s, z=(1.35, 430, 640, 400, 650))


def tiramisu(r):
    s = plate_side(r)
    s += '<g transform="translate(250 450)"><polygon points="0,60 300,60 360,0 60,0" fill="#6B4630"/>'
    s += "".join(f'<circle cx="{r.uniform(10,340):.0f}" cy="{r.uniform(4,56):.0f}" r="{r.uniform(1.5,3.5):.1f}" fill="#3A2417" opacity="0.7"/>' for _ in range(90)) + '<polygon points="0,60 300,60 300,86 0,86" fill="#F4E7C9"/>'
    for i, (c, h) in enumerate([("#F4E7C9", 28), ("#C79458", 46), ("#F4E7C9", 32), ("#C79458", 46), ("#F4E7C9", 14)]):
        pass
    y = 60
    for c, h in [("#F4E7C9", 30), ("#C99A5F", 44), ("#F7EBD0", 34), ("#C99A5F", 44), ("#F7EBD0", 18)]:
        s += f'<rect x="0" y="{y}" width="300" height="{h}" fill="{c}"/><polygon points="300,{y} 360,{y-60} 360,{y-60+h} 300,{y+h}" fill="{"#D9C79F" if c.startswith("#F") else "#A87A44"}"/>'
        y += h
    s += '<path d="M0 124 H300" stroke="#A87A44" stroke-width="2" opacity="0.5"/>'
    s += '</g>'
    s += ''.join(bean(x, y, a, 0.7) for x, y, a in [(380, 440, 30), (470, 430, -20)])
    return svg(s, z=(1.28, 430, 560, 400, 620))


def honey_toast(r):
    s = plate_side(r)
    s += '<g transform="translate(260 430)"><polygon points="0,40 280,40 340,-20 60,-20" fill="#E2A557"/><polygon points="0,40 280,40 280,250 0,250" fill="#D79A48"/><polygon points="280,40 340,-20 340,190 280,250" fill="#B97D33"/>'
    s += '<rect x="14" y="54" width="252" height="182" rx="10" fill="#F6DFA6"/>'
    s += '<path d="M93 40 V250 M186 40 V250 M0 118 H280 M0 186 H280 M60 -20 L120 -20" stroke="#B97D33" stroke-width="5" opacity="0.8"/><path d="M93 -20 L153 -20" stroke="none"/></g>'
    s += '<path d="M330 450 C340 540 360 580 380 520 C400 600 440 590 450 500 C470 560 520 580 530 470" stroke="#E9A21F" stroke-width="12" fill="none" stroke-linecap="round" opacity="0.95"/>'
    s += '<circle cx="436" cy="400" r="98" fill="#000" opacity="0.14" filter="url(#sh2)"/><circle cx="430" cy="392" r="94" fill="#FFF6E0"/><circle cx="430" cy="392" r="94" fill="url(#gloss)" opacity="0.6"/>'
    s += '<path d="M360 332 Q430 300 500 336" stroke="#E9A21F" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M372 364 Q420 396 470 364" stroke="#E9A21F" stroke-width="9" fill="none" stroke-linecap="round"/>'
    s += '<ellipse cx="400" cy="350" rx="30" ry="14" fill="#fff" opacity="0.6"/>'
    s += '<g transform="translate(560 640) rotate(20)"><ellipse rx="16" ry="34" fill="#7FA05A"/></g>'
    return svg(s, z=(1.3, 430, 540, 400, 600))


# ---------- อาหาร ----------
def avocado_toast(r):
    s = wood(r, base="#E5D5B8") + props(r, keep=330)
    s += shadow(400, 500, 290, 290)
    s += '<circle cx="400" cy="500" r="290" fill="url(#cer)" stroke="#D3C8B6" stroke-width="3"/><circle cx="400" cy="500" r="250" fill="none" stroke="#DDD3C2" stroke-width="3"/>'
    s += '<g transform="rotate(-10 400 500)"><rect x="196" y="316" width="416" height="372" rx="50" fill="#000" opacity="0.18" filter="url(#sh2)" transform="translate(8 12)"/>'
    s += '<rect x="190" y="310" width="420" height="380" rx="54" fill="#C9904F"/><rect x="206" y="326" width="388" height="348" rx="42" fill="#E9C58B"/>'
    s += '<rect x="224" y="344" width="352" height="312" rx="32" fill="#9DB45A"/><rect x="224" y="344" width="352" height="312" rx="32" fill="url(#gloss)" opacity="0.4"/>'
    s += "".join(f'<circle cx="{r.uniform(240,560):.0f}" cy="{r.uniform(360,640):.0f}" r="{r.uniform(5,12):.0f}" fill="#B6CB74" opacity="0.7"/>' for _ in range(22))
    for i, (x, y) in enumerate([(270, 400), (330, 430), (390, 460)]):
        s += f'<g transform="translate({x} {y}) rotate({-20+i*6})"><ellipse rx="22" ry="62" fill="#547A2B"/><ellipse rx="16" ry="54" fill="#A9C968"/></g>'
    s += '<g transform="translate(430 560)"><ellipse cx="4" cy="8" rx="70" ry="60" fill="#000" opacity="0.2" filter="url(#sh2)"/><path d="M-70 0 C-72 -52 -30 -70 6 -62 C50 -66 80 -34 70 10 C60 54 10 66 -30 56 C-60 46 -70 28 -70 0Z" fill="#FFFDF8" stroke="#EDE6D6" stroke-width="2"/>'
    s += '<circle cx="-2" cy="-4" r="26" fill="#F2A81D"/><circle cx="-2" cy="-4" r="26" fill="url(#gloss)" opacity="0.7"/><circle cx="-10" cy="-14" r="7" fill="#fff" opacity="0.6"/></g>'
    s += "".join(f'<circle cx="{r.uniform(260,560):.0f}" cy="{r.uniform(380,640):.0f}" r="{r.uniform(1.6,3):.1f}" fill="#C63B26"/>' for _ in range(26))
    s += '</g>'
    for x, y in [(640, 700), (610, 330)]:
        s += f'<g transform="translate({x} {y})"><circle r="32" fill="#000" opacity="0.18" filter="url(#sh2)" transform="translate(4 6)"/><circle r="32" fill="#D63A2A"/><circle r="32" fill="url(#gloss)" opacity="0.7"/><circle cx="-8" cy="-10" r="7" fill="#fff" opacity="0.55"/></g>'
    s += '<g transform="translate(150 700) rotate(-30)"><ellipse rx="18" ry="40" fill="#7FA05A"/></g>'
    return svg(s)


def chicken_sandwich(r):
    s = plate_side(r)
    def half(x, y, rot, shade=1.0):
        t = f'<g transform="translate({x} {y}) rotate({rot})">'
        t += '<rect x="-4" y="8" width="360" height="40" rx="14" fill="#000" opacity="0.18" filter="url(#sh2)"/>'
        layers = [("#D6A25E", 36, "bread"), ("#F4C542", 12, "cheese"), ("#B07A47", 34, "chicken"), ("#D8402C", 18, "tomato"), ("#8CAE4E", 22, "lettuce"), ("#D6A25E", 40, "bread2")]
        yy = 0
        for c, h, k in reversed(layers):
            pass
        yy = 150
        for c, h, k in layers:
            yy -= h
            if k == "lettuce":
                t += f'<path d="M-12 {yy+h} q22 -22 44 0 q22 -22 44 0 q22 -22 44 0 q22 -22 44 0 q22 -22 44 0 q22 -22 44 0 q22 -22 44 0 q22 -22 44 0 V{yy+h-8} H-12Z" fill="{c}" stroke="#6E8F36" stroke-width="2"/>'
            elif k == "cheese":
                t += f'<path d="M-6 {yy} H350 L372 {yy+h+14} L340 {yy+h} H20 L-6 {yy+h+14}Z" fill="{c}"/>'
            elif k == "chicken":
                t += f'<rect x="-4" y="{yy}" width="360" height="{h}" rx="12" fill="{c}"/>' + "".join(f'<path d="M{20+i*48} {yy+4} l16 {h-8}" stroke="#6B4423" stroke-width="5" opacity="0.7"/>' for i in range(7))
            elif k == "tomato":
                t += f'<rect x="4" y="{yy}" width="344" height="{h}" rx="9" fill="{c}"/>' + "".join(f'<circle cx="{30+i*58}" cy="{yy+h/2:.0f}" r="4" fill="#F4A090"/>' for i in range(6))
            else:
                rx = 24 if k == "bread2" else 16
                t += f'<rect x="-8" y="{yy}" width="368" height="{h}" rx="{rx}" fill="{c}"/>'
                if k == "bread2":
                    t += f'<rect x="-8" y="{yy}" width="368" height="{h}" rx="{rx}" fill="url(#gloss)" opacity="0.5"/>' + "".join(f'<ellipse cx="{r.uniform(20,330):.0f}" cy="{yy+r.uniform(8,28):.0f}" rx="5" ry="2.5" fill="#FFF3D6"/>' for _ in range(16))
        t += '</g>'
        return t
    s += half(130, 590, -2)
    s += '<g transform="translate(470 600)"><rect x="-3" y="-120" width="6" height="170" rx="3" fill="#C9A66B"/><circle cy="-124" r="12" fill="#B3263B"/></g>'
    s += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="48" ry="12" transform="rotate({a} {x} {y})" fill="#E7B655" stroke="#C7922F" stroke-width="2"/>' for x, y, a in [(250, 770, -10), (340, 790, 8), (460, 775, -4)])
    return svg(s, z=(1.28, 330, 640, 400, 620))


def carbonara(r):
    s = wood(r, base="#E3D3B4") + props(r, keep=330)
    s += shadow(400, 500, 300, 300)
    s += '<circle cx="400" cy="500" r="300" fill="url(#cer)" stroke="#D3C8B6" stroke-width="3"/><circle cx="400" cy="500" r="238" fill="#F1EADD" stroke="#D9D0C0" stroke-width="3"/>'
    s += '<circle cx="400" cy="500" r="206" fill="#F4E3AB"/>'
    for i in range(34):
        rad = 6 + i * 6.0
        a0 = i * 0.9
        pts = " ".join(f'{400+math.cos(a0+k*0.3)*rad:.0f},{500+math.sin(a0+k*0.3)*rad:.0f}' for k in range(24))
        s += f'<polyline points="{pts}" fill="none" stroke="{r.choice(["#EBCB80","#F7DE98","#E2B968"])}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
    for _ in range(14):
        a, d = r.uniform(0, 6.28), r.uniform(20, 160)
        s += f'<rect x="{400+math.cos(a)*d:.0f}" y="{500+math.sin(a)*d:.0f}" width="26" height="20" rx="4" transform="rotate({r.uniform(0,90):.0f} {400+math.cos(a)*d:.0f} {500+math.sin(a)*d:.0f})" fill="#B8573B" stroke="#8C3A24" stroke-width="2"/>'
    s += "".join(f'<circle cx="{400+math.cos(a)*d:.0f}" cy="{500+math.sin(a)*d:.0f}" r="{r.uniform(1.4,3):.1f}" fill="#2A1B10"/>' for a, d in [(r.uniform(0,6.28), r.uniform(10,190)) for _ in range(70)])
    s += '<circle cx="404" cy="496" r="40" fill="#000" opacity="0.15" filter="url(#sh2)"/><circle cx="400" cy="490" r="38" fill="#F2A81D"/><circle cx="400" cy="490" r="38" fill="url(#gloss)" opacity="0.8"/><circle cx="388" cy="476" r="9" fill="#fff" opacity="0.6"/>'
    s += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="14" transform="rotate({a} {x} {y})" fill="#6E9A3F"/>' for x, y, a in [(340, 420, 30), (462, 560, -40), (350, 570, 70)])
    s += '<g transform="translate(650 760) rotate(-35)"><rect x="-5" y="0" width="10" height="150" rx="5" fill="#D9D9D6"/>' + ''.join(f'<rect x="{-14+i*9}" y="-60" width="4" height="64" rx="2" fill="#D9D9D6"/>' for i in range(4)) + '</g>'
    return svg(s)


# ---------- แกลเลอรี ----------
def g_counter(r):
    w, h = 800, 1000
    s = f'<rect width="{w}" height="{h}" fill="#EADFCB"/><rect y="640" width="{w}" height="360" fill="#684A37"/>'
    s += wood(r, w, h, 640, "#7A573E")
    s += '<rect y="620" width="800" height="40" fill="#8B6446"/><rect y="620" width="800" height="10" fill="#A67B57"/>'
    for x in (160, 400, 640):
        s += f'<line x1="{x}" y1="0" x2="{x}" y2="170" stroke="#33271F" stroke-width="4"/><path d="M{x-60} 250 Q{x} 120 {x+60} 250Z" fill="#33271F"/><ellipse cx="{x}" cy="254" rx="40" ry="14" fill="#FFE9B5"/><ellipse cx="{x}" cy="280" rx="130" ry="70" fill="#FFE9B5" opacity="0.18"/>'
    s += '<rect x="150" y="360" width="500" height="260" rx="20" fill="#33271F"/><rect x="170" y="380" width="460" height="40" rx="8" fill="#4D3B2F"/>'
    s += '<circle cx="260" cy="500" r="38" fill="#D8D4CC"/><circle cx="260" cy="500" r="26" fill="#9C978C"/><circle cx="540" cy="500" r="38" fill="#D8D4CC"/><circle cx="540" cy="500" r="26" fill="#9C978C"/><rect x="360" y="450" width="80" height="150" rx="12" fill="#684A37"/>'
    s += '<rect x="170" y="560" width="460" height="14" fill="#C2C0BA"/>'
    for i, x in enumerate((200, 300, 500, 600)):
        s += f'<rect x="{x}" y="586" width="50" height="34" rx="8" fill="#FBF6EC"/>'
    s += '<g>' + "".join(f'<rect x="{100+i*160}" y="700" width="90" height="170" rx="10" fill="#F5EFE5" opacity="0.18"/>' for i in range(4)) + '</g>'
    return svg(s, w, h)


def g_window(r):
    w, h = 800, 1000
    s = f'<rect width="{w}" height="{h}" fill="#E9DCC5"/><path d="M130 880 V330 Q130 120 400 120 Q670 120 670 330 V880Z" fill="#F7F1E4" stroke="#684A37" stroke-width="22"/>'
    s += '<path d="M400 120 V880 M130 470 H670" stroke="#684A37" stroke-width="12"/>'
    s += '<path d="M150 880 V330 Q150 140 400 140 Q650 140 650 330 V880Z" fill="url(#gloss)" opacity="0.6"/>'
    s += wood(r, w, h, 880, "#8A6444") + '<rect y="860" width="800" height="26" fill="#A67B57"/>'
    s += '<g transform="translate(130 860)"><rect x="-30" y="-120" width="150" height="120" rx="12" fill="#C9AE8A"/>' + "".join(f'<ellipse cx="{45+math.sin(a)*52:.0f}" cy="{-190-abs(math.cos(a))*40:.0f}" rx="22" ry="62" transform="rotate({math.degrees(a):.0f} {45+math.sin(a)*52:.0f} {-190-abs(math.cos(a))*40:.0f})" fill="{r.choice(["#8B9270","#7D8563","#9AA17E"])}"/>' for a in [-1.2, -0.7, -0.2, 0.3, 0.8, 1.3]) + '</g>'
    s += '<ellipse cx="560" cy="900" rx="130" ry="28" fill="#000" opacity="0.25" filter="url(#sh)"/><rect x="460" y="780" width="200" height="30" rx="8" fill="#684A37"/><rect x="540" y="810" width="40" height="90" fill="#4D3524"/>'
    s += '<ellipse cx="560" cy="770" rx="64" ry="16" fill="url(#cer)"/><path d="M500 740 H620 L610 770 H510 Z" fill="url(#cer)"/><ellipse cx="560" cy="740" rx="60" ry="14" fill="#6B4630"/>'
    return svg(s, w, h)


def g_beans(r):
    w = h = 800
    s = '<rect width="800" height="800" fill="#4D3524"/><rect width="800" height="800" fill="url(#gloss)" opacity="0.2"/>'
    for _ in range(120):
        x, y = r.uniform(0, 800), r.uniform(0, 800)
        s += bean(x, y, r.uniform(0, 180), r.uniform(1.0, 1.7)).replace("#3A2417", r.choice(["#3A2417", "#4A2E1D", "#2E1A10", "#553723"]))
    s += '<g transform="translate(430 380)"><circle r="200" fill="#000" opacity="0.2" filter="url(#sh)"/><circle r="190" fill="#D9C5A5"/><circle r="168" fill="#EADFC9"/></g>'
    for _ in range(40):
        a, d = r.uniform(0, 6.28), r.uniform(0, 150)
        s += bean(430 + math.cos(a) * d, 380 + math.sin(a) * d, r.uniform(0, 180), 1.15)
    return svg(s, w, h)


def g_pastry(r):
    w, h = 800, 1000
    s = f'<rect width="{w}" height="{h}" fill="#EFE5D2"/>'
    s += '<rect x="80" y="130" width="640" height="720" rx="18" fill="#33271F"/><rect x="100" y="150" width="600" height="680" rx="8" fill="#FAF4E8"/>'
    for i, y in enumerate((310, 500, 690)):
        s += f'<rect x="100" y="{y}" width="600" height="14" fill="#B58A58"/><rect x="100" y="{y+14}" width="600" height="30" fill="#000" opacity="0.07"/>'
        for j in range(4):
            x = 170 + j * 140
            k = (i + j) % 3
            if k == 0:
                s += f'<g transform="translate({x} {y-8})"><ellipse cy="-44" rx="58" ry="46" fill="url(#gold)"/><path d="M-40 -50 Q0 -80 40 -50 M-34 -30 Q0 -56 34 -30" stroke="#8B5421" stroke-width="4" fill="none" opacity="0.7"/></g>'
            elif k == 1:
                s += f'<g transform="translate({x} {y-8})"><path d="M-52 0 L-44 -50 H44 L52 0Z" fill="#EBDDBD"/><path d="M-60 -48 C-60 -100 60 -100 60 -48Z" fill="url(#gold)"/><circle cx="-14" cy="-70" r="9" fill="#3A3F7C"/><circle cx="20" cy="-62" r="9" fill="#3A3F7C"/></g>'
            else:
                s += f'<g transform="translate({x} {y-8})"><polygon points="-56,0 56,0 56,-48 -56,-48" fill="#F2DFB1"/><rect x="-56" y="-14" width="112" height="14" fill="#A9743F"/><path d="M-50 -48 C-30 -64 0 -50 20 -64 C34 -52 50 -56 56 -48Z" fill="#8C1F3E"/></g>'
    s += '<rect x="100" y="150" width="600" height="680" fill="url(#gloss)" opacity="0.6"/><path d="M130 200 L250 760" stroke="#fff" stroke-opacity="0.5" stroke-width="16"/>'
    s += wood(r, w, h, 860, "#9A7550")
    return svg(s, w, h)


def g_latte_art(r):
    w = h = 800
    s = wood(r, w, h, 0, "#D8C3A0") + shadow(400, 400, 330, 330)
    s += '<circle cx="400" cy="400" r="320" fill="url(#cer)" stroke="#D3C8B6" stroke-width="3"/><circle cx="400" cy="400" r="270" fill="#E9E1D3"/>'
    s += '<defs><radialGradient id="cf2" cx="45%" cy="40%" r="70%"><stop offset="0" stop-color="#C8883F"/><stop offset="1" stop-color="#8A532A"/></radialGradient></defs><circle cx="400" cy="400" r="245" fill="url(#cf2)"/>'
    for i in range(8):
        y = 250 + i * 40
        wd = 190 - abs(i - 3.2) * 24
        s += f'<ellipse cx="400" cy="{y}" rx="{wd:.0f}" ry="26" fill="#FBF1DF"/>'
    s += heart(400, 560, 90, "#FBF1DF") + '<path d="M400 190 V600" stroke="#8A532A" stroke-width="5" opacity="0.6"/>'
    return svg(s, w, h)


def g_flatlay(r):
    w, h = 1000, 750
    s = wood(r, w, h, 0, "#E2D0B0") + napkin(60, 480, 300, 200, -8)
    s += '<g transform="translate(130 120) rotate(-8)"><rect x="8" y="12" width="360" height="460" rx="10" fill="#000" opacity="0.22" filter="url(#sh2)"/><rect width="360" height="460" rx="10" fill="#684A37"/><rect x="18" y="18" width="324" height="424" rx="6" fill="#F5EFE5"/><line x1="40" y1="90" x2="320" y2="90" stroke="#684A37" stroke-width="5"/><line x1="40" y1="120" x2="250" y2="120" stroke="#D9C5A5" stroke-width="4"/>' + "".join(f'<line x1="40" y1="{170+i*34}" x2="{300-(i%3)*30}" y2="{170+i*34}" stroke="#D9C5A5" stroke-width="3"/>' for i in range(7)) + '</g>'
    s += shadow(700, 300, 190, 190, 0.3, 10, 18) + '<circle cx="700" cy="300" r="190" fill="url(#cer)" stroke="#D3C8B6" stroke-width="3"/><circle cx="700" cy="300" r="130" fill="#E9E1D3"/><circle cx="700" cy="300" r="112" fill="#4A2E1E"/><circle cx="700" cy="300" r="100" fill="none" stroke="#B77B3A" stroke-width="5" opacity="0.7"/>'
    s += '<ellipse cx="860" cy="300" rx="38" ry="26" fill="none" stroke="#F2EEE6" stroke-width="18"/>'
    s += '<g transform="translate(560 560) rotate(14)">' + '<ellipse cx="8" cy="12" rx="120" ry="60" fill="#000" opacity="0.2" filter="url(#sh2)"/>' + ''.join(f'<ellipse cx="{(i-2)*40}" cy="{-abs(i-2)*8}" rx="{40+(2-abs(i-2))*8}" ry="42" fill="url(#gold)"/>' for i in range(5)) + '</g>'
    s += '<g transform="translate(820 600) rotate(-10)"><ellipse rx="58" ry="40" fill="none" stroke="#33271F" stroke-width="8"/><ellipse cx="124" rx="58" ry="40" fill="none" stroke="#33271F" stroke-width="8"/><path d="M58 -4 Q62 -10 66 -4" stroke="#33271F" stroke-width="7" fill="none"/></g>'
    return svg(s, w, h)


def g_sign(r):
    w, h = 800, 1000
    s = f'<rect width="{w}" height="{h}" fill="#D9C5A5"/>' + wood(r, w, h, 760, "#8A6444")
    s += '<rect x="90" y="150" width="620" height="520" rx="20" fill="#33271F"/><rect x="110" y="170" width="580" height="480" rx="10" fill="#403126"/>'
    s += '<path d="M470 230 a60 60 0 1 0 46 100 a50 50 0 0 1 -46 -100z" fill="#F5EFE5"/>'
    s += '<rect x="170" y="400" width="300" height="10" rx="5" fill="#F5EFE5"/><rect x="170" y="440" width="230" height="8" rx="4" fill="#D9C5A5"/>'
    for i, y in enumerate((490, 530, 570, 610)):
        s += f'<rect x="170" y="{y}" width="{260-(i%2)*50}" height="7" rx="3" fill="#D9C5A5" opacity="0.7"/><rect x="560" y="{y}" width="60" height="7" rx="3" fill="#D9C5A5" opacity="0.7"/>'
    s += '<rect x="120" y="670" width="14" height="140" fill="#33271F"/><rect x="666" y="670" width="14" height="140" fill="#33271F"/>'
    s += '<g transform="translate(80 800)"><rect x="-10" y="-80" width="130" height="90" rx="10" fill="#C9AE8A"/>' + "".join(f'<ellipse cx="{55+math.sin(a)*40:.0f}" cy="{-110-abs(math.cos(a))*30:.0f}" rx="20" ry="54" transform="rotate({math.degrees(a):.0f} {55+math.sin(a)*40:.0f} {-110-abs(math.cos(a))*30:.0f})" fill="#8B9270"/>' for a in [-1.0, -0.4, 0.2, 0.9]) + '</g>'
    return svg(s, w, h)


def g_mugs(r):
    w, h = 1000, 750
    s = f'<rect width="{w}" height="{h}" fill="#EADFCB"/>'
    for y in (270, 560):
        s += f'<rect x="60" y="{y}" width="880" height="22" rx="6" fill="#8B6446"/><rect x="60" y="{y+22}" width="880" height="26" fill="#000" opacity="0.08"/>'
        for i in range(6):
            x = 130 + i * 140
            c = r.choice(["#FBF6EC", "#D9C5A5", "#684A37", "#8B9270", "#33271F", "#E8D9BE"])
            s += (f'<g transform="translate({x} {y})"><ellipse cx="6" cy="2" rx="52" ry="8" fill="#000" opacity="0.2" filter="url(#sh2)"/>'
                  f'<path d="M-48 0 L-42 -110 Q0 -124 42 -110 L48 0Z" fill="{c}"/><path d="M-48 0 L-42 -110 Q0 -124 42 -110 L48 0Z" fill="url(#gloss)" opacity="0.5"/>'
                  f'<path d="M44 -90 q44 4 36 38 q-8 26 -34 24" stroke="{c}" stroke-width="14" fill="none"/></g>')
    s += '<g transform="translate(820 270)">' + "".join(f'<ellipse cx="{math.sin(a)*30:.0f}" cy="{-70-abs(math.cos(a))*20:.0f}" rx="12" ry="40" transform="rotate({math.degrees(a):.0f} {math.sin(a)*30:.0f} {-70-abs(math.cos(a))*20:.0f})" fill="#8B9270"/>' for a in [-1.0, -0.4, 0.2, 0.9]) + '</g>'
    return svg(s, w, h)


def hero(r):
    w, h = 1200, 900
    s = wood(r, w, h, 0, "#DCC8A6")
    s += f'<g transform="translate(40 20)"><circle cx="880" cy="140" r="150" fill="#F5EFE5" opacity="0.5"/></g>'
    s += napkin(90, 560, 380, 250, -10)
    s += shadow(430, 430, 260, 260, 0.3, 18, 30) + '<circle cx="430" cy="430" r="260" fill="url(#cer)" stroke="#D3C8B6" stroke-width="3"/><circle cx="430" cy="430" r="222" fill="none" stroke="#D9D0C0" stroke-width="3"/>'
    s += '<ellipse cx="640" cy="430" rx="50" ry="34" fill="none" stroke="#F2EEE6" stroke-width="24"/><circle cx="440" cy="444" r="170" fill="#000" opacity="0.16" filter="url(#sh2)"/>'
    s += '<circle cx="430" cy="430" r="170" fill="url(#cer)" stroke="#D3C8B6" stroke-width="3"/><circle cx="430" cy="430" r="154" fill="#E9E1D3"/><circle cx="430" cy="430" r="142" fill="#8A532A"/>'
    for i in range(7):
        s += f'<ellipse cx="430" cy="{340+i*28}" rx="{100-abs(i-2.6)*14:.0f}" ry="17" fill="#FBF1DF"/>'
    s += heart(430, 520, 44, "#FBF1DF")
    s += '<g transform="translate(800 520) rotate(-12)">' + '<ellipse cx="10" cy="14" rx="170" ry="100" fill="#000" opacity="0.2" filter="url(#sh2)"/>' + ''.join(
        f'<ellipse cx="{(i-3)*50}" cy="{-abs(i-3)*14+0}" rx="{50+(3-abs(i-3))*10}" ry="{50+(3-abs(i-3))*8}" fill="url(#gold)"/><path d="M{(i-3)*50-40} {-abs(i-3)*14-6} Q{(i-3)*50} {-abs(i-3)*14-30} {(i-3)*50+40} {-abs(i-3)*14-6}" stroke="#8B5421" stroke-width="5" fill="none" opacity="0.7"/>' for i in range(7)) + '</g>'
    s += props(r, 600, 450, 420, 11)
    s += spoon(190, 640, 60)
    return svg(s, w, h)


# ---------- รายการ ----------
def menu_images():
    R = lambda k: random.Random(k)
    out = {}
    out["espresso"] = cup_topdown(R("espresso"), "#2B170D", "#B57A3B", cup_r=118, saucer_r=215, biscuit=True)
    out["americano"] = cup_topdown(R("americano"), "#3A2214", "#C08A47", cup_r=170, saucer_r=262)
    out["latte"] = cup_topdown(R("latte"), "#A06B3B", "#C79862", art="heart", cup_r=175, saucer_r=265, biscuit=True)
    out["cappuccino"] = cup_topdown(R("cappuccino"), "#8A5A33", "#C69A66", art="foam", cup_r=175, saucer_r=265)
    out["drip-coffee"] = cup_topdown(R("drip"), "#2E1A10", "#9A6A38", cup_r=190, saucer_r=190, handle="left")
    out["matcha-latte"] = glass_drink(R("matcha"), [("#F1ECD9", 0.42), ("#9BB366", 0.3), ("#86A04F", 0.28)], top="matcha", straw="#8B9270")
    out["thai-tea"] = glass_drink(R("thai"), [("#C65E1C", 0.4), ("#E88F45", 0.35), ("#F4E0C0", 0.25)], top="foam", straw="#E4C79A")
    out["dark-cocoa"] = glass_drink(R("cocoa"), [("#3A2016", 0.5), ("#5B3825", 0.3), ("#7A4F34", 0.2)], top="whip", straw="#684A37")
    out["peach-soda"] = glass_drink(R("peach"), [("#F0906B", 0.35), ("#F6B08C", 0.35), ("#FBDCC6", 0.3)], top="none", garnish="peach", bubbles=True, straw="#D9C5A5")
    out["moonbean-latte"] = glass_drink(R("moonbean"), [("#9A5B2B", 0.18), ("#4F2E1B", 0.22), ("#EADBC2", 0.4), ("#F6EAD3", 0.2)], top="cloud", straw="#F5EFE5")
    out["orange-espresso"] = glass_drink(R("orange"), [("#F29A2E", 0.5), ("#C9732A", 0.12), ("#2B1A10", 0.25), ("#4A2E1E", 0.13)], top="none", garnish="orange", straw="#8B9270")
    out["salted-caramel-latte"] = glass_drink(R("caramel"), [("#B8732E", 0.2), ("#F1E2C9", 0.38), ("#7A4B2B", 0.22), ("#F6EAD3", 0.2)], top="cloud", straw="#C9B28A")
    out["coconut-cold-brew"] = glass_drink(R("coconut"), [("#EFEBD9", 0.35), ("#6B4128", 0.15), ("#3A2418", 0.5)], top="none", garnish="coconut", straw="#8B9270")
    out["butter-croissant"] = croissant(R("croissant"))
    out["almond-croissant"] = croissant(R("almond"), almond=True)
    out["cream-scone"] = scone(R("scone"))
    out["blueberry-muffin"] = muffin(R("muffin"))
    out["ny-cheesecake"] = cheesecake(R("cheese"))
    out["chocolate-brownie"] = brownie(R("brownie"))
    out["tiramisu"] = tiramisu(R("tiramisu"))
    out["honey-toast"] = honey_toast(R("honey"))
    out["avocado-toast"] = avocado_toast(R("avocado"))
    out["chicken-sandwich"] = chicken_sandwich(R("sandwich"))
    out["carbonara"] = carbonara(R("carbonara"))
    return out


def main():
    os.makedirs(os.path.join(ROOT, "menu"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "gallery"), exist_ok=True)
    count = 0
    for name, body in menu_images().items():
        open(os.path.join(ROOT, "menu", name + ".svg"), "w").write(body); count += 1
    R = lambda k: random.Random(k)
    gallery = {
        "gallery-01-counter": g_counter(R("g1")), "gallery-02-window": g_window(R("g2")), "gallery-03-beans": g_beans(R("g3")),
        "gallery-04-pastry": g_pastry(R("g4")), "gallery-05-latte-art": g_latte_art(R("g5")), "gallery-06-flatlay": g_flatlay(R("g6")),
        "gallery-07-sign": g_sign(R("g7")), "gallery-08-mugs": g_mugs(R("g8")),
    }
    for name, body in gallery.items():
        open(os.path.join(ROOT, "gallery", name + ".svg"), "w").write(body); count += 1
    open(os.path.join(ROOT, "hero.svg"), "w").write(hero(R("hero")))
    open(os.path.join(ROOT, "about-main.svg"), "w").write(g_window(R("about")))
    print("created", count + 2, "files")


if __name__ == "__main__":
    main()
