import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, skia
from nb import *
import nb

SLUG = "kursun-kalem-neden-yazar"
YEL = "#ffc94a"; WOOD = "#e8c08a"; GRAPH = "#4a4f57"; GRL = "#8a93a0"; PAPER = "#f4efe2"; ERAS = "#ff8fa3"; CLAY = "#c9a27a"
nb.THEME.update(bg=["#2c3a4a", "#1b2633", "#0f161e"], accent=YEL)
NARRATION = [
 "Kurşun kalem neden yazar? Üstelik içinde hiç kurşun yok!",
 "Kalemin ucu kurşun değildir. Grafit denen bir karbon türüyle, kilin karışımıdır.",
 "Grafit, üst üste dizilmiş ince karbon katmanlarından oluşur. Katmanlar birbirine çok zayıf bağlıdır.",
 "Kalemi kâğıda sürttüğümüzde, bu katmanlar kolayca kayar ve kopar. Ufacık grafit pulları kâğıdın üzerinde kalır.",
 "Gördüğümüz gri çizgi, işte bu pullardır. Silgi ise pulları kâğıttan söküp alır.",
 "Kalemdeki harfler de bunu anlatır. Be harfi siyahlığı, Ha harfi sertliği gösterir. Grafit arttıkça uç yumuşar, iz koyulaşır.",
 "Kalem yazmıyor; katman katman grafit bırakıyor. Neden böyle? Artık biliyorsunuz.",
]

def pencil(c, x, y, ang, L=520, w=70, a=1.0):
    """Ucu (x, y) noktasında, ang derece yönünde gövdesi uzanan kalem."""
    c.save(); c.translate(x, y); c.rotate(ang)
    hw = w / 2; cone = w * 1.5
    poly(c, [(0, 0), (cone, -hw), (cone, hw)], WOOD, a)
    poly(c, [(0, 0), (cone * 0.33, -hw * 0.33), (cone * 0.33, hw * 0.33)], GRAPH, a)
    c.drawRect(skia.Rect.MakeLTRB(cone, -hw, L, hw), fill(YEL, a))
    c.drawRect(skia.Rect.MakeLTRB(cone, -hw * 0.33, L, hw * 0.33), fill("#ffdf85", a))
    c.drawRect(skia.Rect.MakeLTRB(L, -hw, L + w * 0.6, hw), fill("#c7ccd3", a))
    for k in range(3): line(c, L + 6 + k * w * 0.2, -hw, L + 6 + k * w * 0.2, hw, "#9aa1aa", 4, a)
    rrect(c, L + w * 0.6, -hw, w * 0.8, w, w * 0.25, ERAS, a)
    c.restore()

def squiggle(u, x0=250, x1=760, y=1000):
    x = lerp(x0, x1, u); return x, y + 55 * math.sin(u * 4 * math.pi)

def hero(c, t):
    c.save(); c.translate(540, 900); c.rotate(-6); c.translate(-540, -900)
    rrect(c, 190, 720, 700, 380, 20, PAPER, 0.95)
    for k in range(4): line(c, 220, 790 + k * 80, 860, 790 + k * 80, "#a9c4e0", 3, 0.6)
    u = (t * 0.28) % 1.0
    n = int(u * 80)
    for k in range(n):
        xa, ya = squiggle(k / 80); xb, yb = squiggle((k + 1) / 80)
        line(c, xa, ya, xb, yb, GRAPH, 9)
    px, py = squiggle(u)
    pencil(c, px, py, -55, 330, 64)
    c.restore()

def i1(c, t, d):
    # "kurşun" üstü çizili
    a0 = ss(0.4, 0.9, t)
    text(c, "kurşun", 540, 600, 64, THEME["text"], a0)
    k = ss(1.0, 1.4, t)
    if k > 0: line(c, 380, 580, lerp(380, 700, k), 580, RED, 12)
    # grafit + kil = uç
    g = ss(1.8, 2.4, t)
    rng = np.random.default_rng(4)
    for _ in range(26):
        circ(c, 260 + rng.normal(0, 55), 800 + rng.normal(0, 40), 14, GRAPH, g)
    for _ in range(14):
        circ(c, 800 + rng.normal(0, 50), 800 + rng.normal(0, 38), 14, CLAY, ss(2.6, 3.2, t))
    text(c, "+", 540, 820, 80, THEME["text"], ss(2.4, 2.8, t))
    tag(c, "grafit (karbon)", 260, 950, GRL, g, 36, "c", "Bold")
    tag(c, "kil", 800, 950, CLAY, ss(2.6, 3.2, t), 36, "c", "Bold")
    h = ss(3.6, 4.4, t)
    if h > 0: pencil(c, lerp(1100, 230, eout(h)), 1060, 0, 640, 70)

def layer(c, x, y, w, color=GRAPH, a=1.0, atoms=True):
    rrect(c, x, y - 10, w, 20, 10, color, a)
    if atoms:
        for k in range(int(w // 46)):
            circ(c, x + 23 + k * 46, y, 9, "#c4ccd6", a)

def i2(c, t, d):
    ys = [620, 720, 820, 920, 1020]
    for i, y in enumerate(ys):
        a = ss(0.4 + i * 0.25, 0.8 + i * 0.25, t)
        layer(c, 170, y, 740, GRAPH, a)
    q = ss(2.4, 3.0, t)
    for i in range(len(ys) - 1):
        for k in range(5):
            x = 230 + k * 150
            for j in range(4):
                y0 = ys[i] + 18 + j * 18
                line(c, x, y0, x, y0 + 9, "#ffffff", 4, 0.55 * q)
    tag(c, "güçlü bağ: katman içinde", 540, 560, GRL, ss(1.6, 2.1, t), 34, "c", "Bold")
    tag(c, "zayıf bağ: katmanlar arası", 540, 1110, YEL, ss(3.2, 3.7, t), 38, "c", "Bold")

def i3(c, t, d):
    rrect(c, 90, 1040, 900, 90, 14, PAPER, 0.95)
    tag(c, "kâğıt", 940, 1100, "#6b6b6b", 0.9, 30, "r", "Bold")
    ys = [600, 680, 760, 840, 920]
    for i, y in enumerate(ys):
        off = (ss(0.9, 2.6, t) * (i - 2) * 70)
        layer(c, 220 + off, y, 600, GRAPH, 1)
    # alttan kopan pullar
    p = t - 2.4
    if p > 0:
        for k in range(7):
            tk = p - k * 0.3
            if tk <= 0: continue
            u = min(1, tk / 0.9)
            x = 260 + k * 85; y = lerp(940, 1062, eout(u))
            layer(c, x, y, 60, GRAPH, 1, atoms=False)
    tag(c, "katmanlar kayar", 540, 520, THEME["text"], ss(1.2, 1.7, t), 40, "c", "Bold")
    tag(c, "pullar kâğıtta kalır", 540, 1000, YEL, ss(3.8, 4.3, t), 38, "c", "Bold")

def i4(c, t, d):
    rrect(c, 90, 560, 900, 560, 20, PAPER, 0.95)
    line(c, 160, 680, 920, 680, GRAPH, 14)
    # büyüteç
    m = ss(0.6, 1.2, t)
    c.save(); c.clipRRect(skia.RRect.MakeOval(skia.Rect.MakeXYWH(410, 740, 260, 260)))
    rng = np.random.default_rng(7)
    for _ in range(18):
        x = 440 + rng.uniform(0, 200); y = 780 + rng.uniform(0, 180)
        c.save(); c.translate(x, y); c.rotate(float(rng.uniform(-40, 40)))
        rrect(c, -22, -7, 44, 14, 6, GRAPH, m); c.restore()
    c.restore()
    circ(c, 540, 870, 130, "#555c66", m, sw=10)
    line(c, 632, 962, 690, 1020, "#555c66", 18, m)
    tag(c, "grafit pulları", 270, 880, "#3b3f46", ss(1.2, 1.7, t), 34, "c", "Bold")
    # silgi
    e = ss(2.8, 4.2, t)
    if e > 0:
        ex = lerp(160, 920, e)
        c.drawRect(skia.Rect.MakeLTRB(155, 665, ex, 695), fill(PAPER, 1))
        rrect(c, ex - 40, 620, 110, 70, 16, ERAS)
        rrect(c, ex - 40, 650, 110, 40, 12, "#e86f86")
        for k in range(4): circ(c, ex - 60 - k * 30, 715 + (k % 2) * 14, 6, GRAPH, 0.6 * (1 - k / 4))
    tag(c, "silgi pulları söker", 540, 1095, "#c24763", ss(3.6, 4.1, t), 34, "c", "Bold")

SCENES = [
 title_scene("Kurşun kalem", "neden yazar?", "İçinde kurşun bile yok", hero),
 reason_scene("NEDEN 1", "Uç: grafit ve kil", ["Kalemin ucu kurşun değil; grafit", "denen karbon ile kilin karışımı."], i1),
 reason_scene("NEDEN 2", "Grafit katman katman", ["Grafit ince karbon katmanlarıdır;", "katmanlar birbirine zayıf bağlı."], i2),
 reason_scene("NEDEN 3", "Katmanlar kayıp kopar", ["Sürttükçe katmanlar kayar, kopar;", "pullar kâğıdın üzerinde kalır."], i3),
 reason_scene("NEDEN 4", "Çizgi = grafit pulları", ["Gri çizgi bu ufacık pullardır;", "silgi onları kâğıttan söker."], i4),
 cards_scene("BONUS", "Kalemdeki harfler", [("B: siyahlık", "Daha çok grafit, daha koyu iz"), ("H: sertlik", "Daha sert uç, daha açık iz"), ("HB: tam ortası", "Günlük yazı için dengeli")]),
 end_scene("Kalem yazmıyor;", "grafit bırakıyor.", hero),
]
if __name__ == "__main__":
    nb.main(SLUG, NARRATION, SCENES)
