import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, skia
from nb import *
import nb

SLUG = "kar-tanesi-neden-altigen"
nb.THEME.update(bg=["#3b4d8f", "#26306a", "#141a3d"], accent="#a8ecff")
NARRATION = [
 "Kar taneleri neden hep altı kollu? Cevap, su molekülünün içinde saklı.",
 "Kar tanesi bulutta doğar. Çoğu zaman minik bir toz zerresinin etrafında, küçük bir buz parçası oluşur.",
 "Su molekülleri donarken birbirine altıgen halkalar halinde kenetlenir. Yani buzun kristal yapısı altıgendir.",
 "Su buharı doğrudan kristalin üzerine yapışır. Önce küçük, altıgen bir levha oluşur. Sonra altı köşesinden dallar filizlenir.",
 "Altı kol aynı anda, aynı sıcaklık ve nemde büyür; bu yüzden birbirine benzer. Ama her tane farklı bir yoldan düştüğü için, taneler birbirinden farklı görünür.",
 "Peki şekli ne belirler? Sıcaklık, levha mı sütun mu olacağını seçer. Nem ise dalları süsler. Çoğu kar tanesi de aslında kusurludur.",
 "Kar tanesi altıgen, çünkü buz altıgen. Neden böyle? Artık biliyorsunuz.",
]
ICE = "#d8f1ff"

def flake(c, x, y, r, rot=0.0, a=1.0, color="#ffffff", w=None, grow=1.0, style=0):
    w = w or max(3, r * 0.11)
    for k in range(6):
        ang = rot + k * math.pi / 3; ca, sa = math.cos(ang), math.sin(ang); R = r * grow
        line(c, x, y, x + ca * R, y + sa * R, color, w, a)
        fs = ((0.45, 0.32), (0.72, 0.22)) if style == 0 else ((0.35, 0.18), (0.6, 0.3), (0.85, 0.15)) if style == 1 else ((0.55, 0.38),)
        for f, L in fs:
            if f > grow: continue
            bx, by = x + ca * r * f, y + sa * r * f; LL = r * L * clamp((grow - f) / 0.25)
            for s_ in (-1, 1):
                b = ang + s_ * 0.8; line(c, bx, by, bx + math.cos(b) * LL, by + math.sin(b) * LL, color, w * 0.8, a)
    circ(c, x, y, w * 0.9, color, a)

def hexa(c, x, y, r, rot=0.0, a=1.0, col=ICE):
    pts = [(x + r * math.cos(rot + k * math.pi / 3), y + r * math.sin(rot + k * math.pi / 3)) for k in range(6)]
    poly(c, pts, col, 0.45 * a); poly(c, pts, "#ffffff", 0.95 * a, sw=4)

_r = np.random.default_rng(11)
FALL = [(float(_r.uniform(130, 950)), float(_r.uniform(0, 1)), float(_r.uniform(14, 24)), float(_r.uniform(0, 6))) for _ in range(12)]
def hero(c, t):
    for (x, ph, r, rt) in FALL:
        y = 640 + ((ph + t * 0.1) % 1) * 500
        if abs(x - 540) < 200 and 700 < y < 1100: continue
        flake(c, x + 16 * math.sin(t * 1.2 + rt), y, r, rt + t * 0.5, 0.6)
    hexa(c, 540, 900, 70, t * 0.2, 0.5)
    flake(c, 540, 900, 200, t * 0.2, 1.0, "#ffffff", 16)

def mol(c, x, y, ang, s=1.0, a=1.0):
    for d_ in (-0.9, 0.9):
        hx, hy = x + math.cos(ang + d_) * 30 * s, y + math.sin(ang + d_) * 30 * s
        line(c, x, y, hx, hy, "#ffffff", 7 * s, a); circ(c, hx, hy, 13 * s, "#ffffff", a)
    circ(c, x, y, 22 * s, "#ff6f7d", a)

def i1(c, t, d):
    cloud(c, 540, 600, 1.6, 0.25)
    for k in range(16):
        ang = k * 2.4; rr = 150 + (k * 37) % 110; x = 540 + math.cos(ang) * rr * 1.7; y = 880 + math.sin(ang) * rr * 0.55
        if abs(x - 540) < 170 or not 80 < x < 1000: continue
        drop(c, x, y, 12, 0.5)
    circ(c, 540, 860, 14, "#b08a5a")
    a = ss(0.9, 1.4, t); tag(c, "toz zerresi", 830, 760, "#e6c89a", a, 38, "c", "Bold"); arrow(c, 760, 780, 575, 845, "#e6c89a", 5, a, 16)
    k = pop(t, 2.2, 0.6)
    if k > 0: hexa(c, 540, 860, 70 * k, 0.0, 1.0)
    if k > 0: circ(c, 540, 860, 12, "#b08a5a")
    tag(c, "minik buz parçası", 540, 1050, THEME["accent"], ss(2.6, 3.1, t), 42, "c", "Bold")

RING = [(540 + 170 * math.cos(k * math.pi / 3 + math.pi / 6), 830 + 170 * math.sin(k * math.pi / 3 + math.pi / 6)) for k in range(6)]
def i2(c, t, d):
    for k in range(6):
        (x0, y0), (x1, y1) = RING[k], RING[(k + 1) % 6]
        q = ss(2.2 + k * 0.25, 2.6 + k * 0.25, t)
        if q > 0: line(c, x0, y0, lerp(x0, x1, q), lerp(y0, y1, q), THEME["accent"], 6, 0.75)
    for k, (x, y) in enumerate(RING):
        a = ss(0.5 + k * 0.22, 0.9 + k * 0.22, t)
        ang = k * math.pi / 3 + math.pi / 6 + math.pi
        mol(c, x, y, ang, 1.2, a)
    tag(c, "su molekülü", 540, 570, "#ffb3bb", ss(0.8, 1.3, t), 38, "c", "Bold")
    a = ss(3.4, 4.0, t)
    if a > 0: hexa(c, 540, 830, 230, math.pi / 6, 0.35 * a)
    tag(c, "altıgen halka", 540, 1155, THEME["accent"], a, 44, "c", "Bold")

_r3 = np.random.default_rng(4)
VAP = [(float(_r3.uniform(0, 6.28)), float(_r3.uniform(0, 1))) for _ in range(18)]
def i3(c, t, d):
    for (ang, ph) in VAP:
        u = (ph + t * 0.35) % 1; R = lerp(400, 150, u)
        circ(c, 540 + math.cos(ang) * R, 840 + math.sin(ang) * R * 0.85, 9, "#ffffff", 0.55 * math.sin(u * math.pi))
    g = ss(0.4, 2.2, t); hexa(c, 540, 840, 40 + 60 * g, 0, 1)
    br = ss(3.4, 6.0, t)
    if br > 0: flake(c, 540, 840, 255, 0, 1.0, "#ffffff", 13, grow=0.3 + 0.7 * br, style=1)
    hexa(c, 540, 840, 40 + 60 * g, 0, 1)
    tag(c, "altıgen levha", 540, 535, THEME["accent"], ss(1.6, 2.1, t), 40, "c", "Bold")
    tag(c, "köşelerden dallar", 540, 1170, "#ffffff", ss(3.8, 4.3, t), 40, "c", "Bold")

def i4(c, t, d):
    g = ss(0.4, 3.0, t)
    flake(c, 540, 720, 190, 0.1, 1.0, "#ffffff", 13, grow=0.25 + 0.75 * g)
    tag(c, "aynı sıcaklık, aynı nem", 540, 960, THEME["accent"], ss(1.5, 2.0, t), 38, "c", "Bold")
    for k, (x, st, rt) in enumerate(((250, 2, 0.3), (540, 1, 0.0), (830, 0, 0.5))):
        a = ss(4.8 + k * 0.4, 5.3 + k * 0.4, t)
        if a > 0: flake(c, x, 1060, 70, rt + t * 0.3, a, ICE, 6, style=st)
    tag(c, "ama her tane farklı", 540, 1175, "#ffffff", ss(6.2, 6.7, t), 38, "c", "Bold")

SCENES = [
 title_scene("Kar tanesi", "neden altıgen?", "Sır su molekülünde", hero),
 reason_scene("NEDEN 1", "Bulutta doğar", ["Minik bir toz zerresinin etrafında", "küçük bir buz parçası oluşur."], i1),
 reason_scene("NEDEN 2", "Buz altıgen dizilir", ["Su molekülleri altıgen halkalar", "halinde birbirine kenetlenir."], i2),
 reason_scene("NEDEN 3", "Köşelerden dallar", ["Buhar kristale yapışır: önce altıgen", "levha, sonra köşelerden dallar."], i3),
 reason_scene("NEDEN 4", "Altı kol, aynı koşul", ["Kollar aynı sıcaklık ve nemde büyür;", "ama her tanenin yolu farklıdır."], i4),
 cards_scene("BONUS", "Şekli ne belirler?", [("Sıcaklık şekli seçer", "Levha, sütun ya da yıldız"), ("Nem dalları süsler", "Nemli havada daha çok dal"), ("Çoğu tane kusurlu", "Kusursuz yıldız nadirdir")]),
 end_scene("Kar tanesi altıgen,", "çünkü buz altıgen.", hero),
]
if __name__ == "__main__":
    nb.main(SLUG, NARRATION, SCENES)
