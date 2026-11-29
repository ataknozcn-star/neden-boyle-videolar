import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, skia
from nb import *
import nb

SLUG = "termos-nasil-sicak-tutar"
TEA = "#d9822b"; TEAL = "#d4a017"; STEEL = "#b9c3cc"; STEEL2 = "#8e99a4"; VAC = "#0d1b24"; HOT = "#ff6b4a"; COOL = "#6ec6f0"; SILV = "#e6edf2"
nb.THEME.update(bg=["#1f4a52", "#143239", "#0b1d21"], accent="#ffa45c")
NARRATION = [
 "Termos, çayı saatlerce nasıl sıcak tutar? Sırrı, iki duvarın arasında saklı.",
 "Termosun iç içe iki duvarı vardır. Aradaki havanın neredeyse tamamı boşaltılmıştır. Buna vakum denir.",
 "Isı, moleküllerin birbirine çarpmasıyla iletilir. Vakumda çarpışacak molekül yoktur, bu yüzden ısı karşıya geçemez.",
 "Sıcak hava yükselip dolaşarak da ısı taşır. Boşlukta hava olmadığı için bu akış da olmaz.",
 "Isı, ışıma olarak da yayılır. Duvarların parlak yüzeyi, bu ışımanın çoğunu bir ayna gibi içeri geri yansıtır.",
 "Kapak da önemlidir; buharın ve sıcak havanın üstten kaçmasını engeller. Aynı düzen, soğuk içeceği de soğuk tutar. Yine de ısı, zamanla en çok boyun ve kapaktan sızar.",
 "Termos ısıtmaz; ısının kaçış yollarını kapatır. Neden böyle? Artık biliyorsunuz.",
]

def flask(c, cx, top, s=1.0, a=1.0, fillk=0.85, vac=1.0, t=0.0, steam=True):
    """Kesit görünümlü termos: dış gövde, vakum boşluğu, parlak iç duvar, çay, kapak."""
    W_, H_ = 300 * s, 470 * s; x = cx - W_ / 2; y = top
    rrect(c, x, y, W_, H_, 46 * s, STEEL, a)
    rrect(c, x + 22 * s, y + 22 * s, W_ - 44 * s, H_ - 44 * s, 32 * s, mixcol("#5a6b78", VAC, vac), a)
    ix, iy, iw, ih = x + 46 * s, y + 46 * s, W_ - 92 * s, H_ - 92 * s
    rrect(c, ix, iy, iw, ih, 24 * s, SILV, a)
    rrect(c, ix + 9 * s, iy + 9 * s, iw - 18 * s, ih - 18 * s, 18 * s, "#2a1a10", a)
    lh = (ih - 18 * s) * fillk
    rrect(c, ix + 9 * s, iy + ih - 9 * s - lh, iw - 18 * s, lh, 18 * s, TEA, a)
    # kapak
    rrect(c, cx - 95 * s, y - 70 * s, 190 * s, 84 * s, 22 * s, "#c0392b", a)
    rrect(c, cx - 70 * s, y - 92 * s, 140 * s, 30 * s, 12 * s, "#e0533f", a)
    if steam:
        for k in range(3):
            u = (t * 0.6 + k / 3) % 1
            xx = cx - 50 * s + k * 50 * s + 12 * s * math.sin(u * 6 + k)
            circ(c, xx, y - 110 * s - u * 120 * s, (14 + 12 * u) * s, "#ffffff", a * 0.35 * (1 - u))

def hero_end(c, t):
    flask(c, 540, 700, 0.95, t=t)

def i1(c, t, d):
    vac = ss(2.6, 4.0, t)
    flask(c, 400, 600, 1.08, vac=vac, t=t, steam=False)
    # boşluktan çıkan hava molekülleri
    rng = np.random.default_rng(3)
    for k in range(18):
        side = -1 if k % 2 else 1
        bx = 400 + side * (140 + rng.uniform(-6, 6)); by = rng.uniform(660, 1080)
        u = clamp((t - 2.6 - k * 0.06) / 1.2)
        circ(c, bx + side * 80 * u, by - 40 * u, 9, "#dfe7ec", (1 - u) * ss(0.4, 0.9, t))
    for (lbl, y, tx, a0) in (("dış duvar", 640, 560, 0.8), ("iç duvar", 780, 507, 1.3), ("vakum", 960, 537, 3.6)):
        al = ss(a0, a0 + 0.5, t); cl = THEME["accent"] if lbl == "vakum" else THEME["text"]
        line(c, 650, y, tx, y, cl, 5, al); circ(c, tx, y, 9, cl, al)
        tag(c, lbl, 670, y + 12, cl, al, 42, "l", "Bold" if lbl == "vakum" else "Medium")

def walls(c):
    rrect(c, 120, 640, 90, 420, 18, HOT); tag(c, "sıcak", 165, 610, "#ffb09e", 1, 34, "c", "Bold")
    rrect(c, 870, 640, 90, 420, 18, COOL); tag(c, "dış", 915, 610, "#a9dcf5", 1, 34, "c", "Bold")

def i2(c, t, d):
    walls(c)
    fade = 1 - ss(3.6, 4.4, t)
    rng = np.random.default_rng(7)
    for k in range(20):
        bx = rng.uniform(260, 820); by = rng.uniform(680, 1020); ph = rng.uniform(0, 6)
        hotk = clamp((bx - 240) / 600)
        col_ = mixcol(HOT, COOL, hotk)
        circ(c, bx + 18 * math.sin(t * 7 + ph), by + 14 * math.cos(t * 6 + ph * 1.3), 14, col_, fade * ss(0.5, 1.0, t))
    tag(c, "hava: molekül molekül iletir", 540, 1110, THEME["text"], ss(1.2, 1.7, t) * fade, 34, "c")
    g = ss(4.4, 4.9, t)
    arrow(c, 260, 850, 520, 850, HOT, 12, g, 30)
    line(c, 610, 790, 710, 910, RED, 14, g); line(c, 710, 790, 610, 910, RED, 14, g)
    tag(c, "vakum: molekül yok, geçiş yok", 540, 1110, THEME["accent"], ss(4.8, 5.3, t), 34, "c", "Bold")

def loop(c, t, a):
    # dikdörtgen bir döngü üzerinde akan oklar
    pts = [(300, 1000), (300, 700), (780, 700), (780, 1000)]
    per = sum(math.dist(pts[i], pts[(i + 1) % 4]) for i in range(4))
    for k in range(8):
        u = ((t * 0.18 + k / 8) % 1) * per
        for i in range(4):
            p0, p1 = pts[i], pts[(i + 1) % 4]; L = math.dist(p0, p1)
            if u <= L:
                f0 = u / L; f1 = min(1, (u + 50) / L)
                cl = mixcol(HOT, COOL, (lerp(p0[0], p1[0], f0) - 300) / 480)
                arrow(c, lerp(p0[0], p1[0], f0), lerp(p0[1], p1[1], f0), lerp(p0[0], p1[0], f1), lerp(p0[1], p1[1], f1), cl, 10, a, 22)
                break
            u -= L

def i3(c, t, d):
    walls(c)
    fade = 1 - ss(3.0, 3.8, t)
    loop(c, t, ss(0.5, 1.0, t) * fade)
    tag(c, "sıcak hava yükselir, dolaşır", 540, 1110, THEME["text"], ss(1.0, 1.5, t) * fade, 34, "c")
    g = ss(3.8, 4.3, t)
    for k in range(5):
        circ(c, 380 + k * 80, 850, 6, THEME["text"], 0.35 * g)
    tag(c, "boşlukta akacak hava yok", 540, 1110, THEME["accent"], ss(4.0, 4.5, t), 34, "c", "Bold")

def i4(c, t, d):
    # ortada sıcak çay, çevresinde parlak duvar yayı
    circ(c, 540, 820, 120, TEA); circ(c, 540, 820, 120, "#ffcf8a", 0.6, sw=6)
    tag(c, "çay", 540, 835, "#2a1a10", 1, 44, "c", "Bold")
    sh = ss(0.6, 1.2, t)
    p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(540 - 260, 820 - 260, 520, 520), 0, 360)
    c.drawPath(p, stroke(SILV, 22, sh))
    c.drawPath(p, stroke("#ffffff", 6, sh * (0.5 + 0.5 * math.sin(t * 3))))
    for k in range(6):
        ang = k * math.pi / 3 + 0.5
        u = ((t - 1.4) * 0.55 + k * 0.11) % 1 if t > 1.4 else -1
        if u < 0: continue
        r = 130 + 120 * (u * 2 if u < 0.5 else (1 - u) * 2)
        cl = HOT if u < 0.5 else THEME["accent"]
        circ(c, 540 + math.cos(ang) * r, 820 + math.sin(ang) * r, 13, cl, 0.95)
    tag(c, "parlak yüzey", 540, 530, SILV, ss(1.0, 1.5, t), 38, "c", "Bold")
    tag(c, "ışıma geri döner", 540, 1150, THEME["accent"], ss(2.6, 3.1, t), 38, "c", "Bold")

SCENES = [
 title_scene("Termos sıcağı", "nasıl korur?", "İki duvarın arasındaki sır", hero_end),
 reason_scene("NEDEN 1", "İki duvar, arada boşluk", ["İç içe iki duvar var; aradaki", "hava boşaltılmış: buna vakum denir."], i1),
 reason_scene("NEDEN 2", "İletim durur", ["Isı molekül çarpışmasıyla iletilir;", "vakumda çarpışacak molekül yok."], i2),
 reason_scene("NEDEN 3", "Hava akışı durur", ["Sıcak hava dolaşarak ısı taşır;", "boşlukta hava olmadığı için akamaz."], i3),
 reason_scene("NEDEN 4", "Işıma geri yansır", ["Isı ışıma olarak da yayılır;", "parlak yüzey onu içeri yansıtır."], i4),
 cards_scene("BONUS", "Kapak ve soğuk içecek", [("Kapak üstü kapatır", "Buhar ve sıcak hava kaçamaz"), ("Soğuğu da korur", "Dışarıdaki ısı da içeri giremez"), ("Yine de yavaş soğur", "Isı en çok boyun ve kapaktan sızar")]),
 end_scene("Termos ısıtmaz;", "kaçış yollarını kapatır.", hero_end),
]
if __name__ == "__main__":
    nb.main(SLUG, NARRATION, SCENES)
