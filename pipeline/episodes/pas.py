import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, skia
from nb import *
import nb

SLUG = "demir-neden-paslanir"
nb.THEME.update(bg=["#4a2a1c", "#2c1812", "#160c09"], accent="#ff9a5a")
NARRATION = [
 "Demir neden paslanır? Kırmızı kabuğun sırrı.",
 "Demir atomları elektronlarını kolayca verir. Havadaki oksijen bu elektronları kapar ve demirle birleşir.",
 "Ama bunun için su da gerekir. Kuru havada demir çok yavaş paslanır. Su ve oksijen birlikte olunca pas hızla oluşur.",
 "Tuz işi daha da hızlandırır. Tuzlu suda elektrik yükleri kolayca taşınır. Bu yüzden deniz kenarında pas çabuk oluşur.",
 "Pas gevşek ve gözeneklidir. Alüminyumun oksit tabakası gibi koruyucu değildir. Su ve hava, alttaki demire ulaşmaya devam eder.",
 "Peki paslanmayı ne yavaşlatır? Boya ve yağ, demiri sudan ve havadan ayırır. Çinko kaplamada ise önce çinko aşınır.",
 "Pas, demirin oksijenle yavaş yavaş birleşmesidir. Neden böyle? Artık biliyorsunuz.",
]
IRON, IRON_D, RUST, RUST_L = "#9aa3ad", "#6b737c", "#a8481f", "#d97a3a"
_r = np.random.default_rng(7)
SPOTS = [(float(_r.uniform(-22, 22)), float(_r.uniform(0, 1)), float(_r.uniform(10, 24)), float(_r.uniform(0.4, 2.6))) for _ in range(16)]

def nail(c, x, y0, y1, w, spots=0.0, t=0.0):
    """Dikey çivi: başı y0'da, ucu y1'de. spots 0..1 pas lekesi miktarı."""
    rrect(c, x - w * 2, y0, w * 4, w * 0.8, w * 0.3, IRON_D)
    rrect(c, x - w / 2, y0 + w * 0.6, w, (y1 - y0) - w * 2.2, w * 0.2, IRON)
    poly(c, [(x - w / 2, y1 - w * 1.65), (x + w / 2, y1 - w * 1.65), (x, y1)], IRON)
    line(c, x - w * 0.2, y0 + w, x - w * 0.2, y1 - w * 2, "#ffffff", w * 0.12, 0.35)
    if spots > 0:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x - w / 2, y0 + w * 0.6, x + w / 2, y1 - w * 1.6))
        for dx, fy, r, t0 in SPOTS:
            k = clamp(spots * 3.2 - t0)
            if k <= 0: continue
            yy = lerp(y0 + w, y1 - w * 2, fy)
            circ(c, x + dx * w / 60, yy, r * w / 60 * k * 1.4, RUST)
            circ(c, x + dx * w / 60 - 3, yy - 3, r * w / 60 * k * 0.6, RUST_L, 0.8)
        c.restore()

def hero(c, t):
    nail(c, 540, 600, 1220, 70, ss(0.3, 3.0, t), t)
    for k in range(3):
        u = ((t * 0.5 + k / 3) % 1)
        drop(c, 400 - k * 40, lerp(620, 1150, eout(u)), 22, ss(0, 0.15, u) * (1 - ss(0.8, 1, u)))
    tag(c, "Fe", 700, 760, IRON, 1, 60, "l", "Bold")
    tag(c, "+ O2", 700, 840, BLUE, ss(0.8, 1.3, t), 48, "l", "Bold")

def i1(c, t, d):
    node(c, 260, 820, "Fe", 1, IRON, pulse=(t * 0.8) % 1)
    node(c, 820, 820, "O", 1, BLUE)
    tag(c, "demir", 260, 920, IRON, 1, 36, "c")
    tag(c, "oksijen", 820, 920, BLUE, 1, 36, "c")
    for k in range(3):
        t0 = 0.8 + k * 0.7; u = ss(t0, t0 + 1.2, t)
        if t < t0: continue
        x = lerp(340, 740, u); y = 820 - 140 * math.sin(u * math.pi)
        circ(c, x, y, 16, GOLD); text(c, "e", x, y + 9, 24, "#2c1812")
    tag(c, "elektron verir", 540, 600, GOLD, ss(1.2, 1.7, t), 38, "c", "Bold")
    m = ss(3.6, 4.4, t)
    if m > 0:
        rrect(c, 380, 1000, 320, 110, 30, RUST, m)
        text(c, "pas", 540, 1072, 52, CREAM, m)
        arrow(c, 270, 950, 390, 1030, RUST_L, 7, m, 18); arrow(c, 810, 950, 690, 1030, RUST_L, 7, m, 18)

def i2(c, t, d):
    rrect(c, 90, 520, 420, 620, 36, CREAM, 0.07); rrect(c, 570, 520, 420, 620, 36, CREAM, 0.07)
    tag(c, "kuru hava", 300, 590, CREAM, 1, 40, "c", "Bold")
    tag(c, "su + oksijen", 780, 590, BLUE, 1, 40, "c", "Bold")
    nail(c, 300, 650, 1110, 52, 0.08 * ss(1, 6, t), t)
    nail(c, 780, 650, 1110, 52, ss(2.0, 4.8, t), t)
    for k in range(3):
        u = ((t * 0.6 + k / 3) % 1)
        drop(c, 700 + k * 80, lerp(640, 1060, u), 16, ss(0, 0.15, u) * (1 - ss(0.8, 1, u)))
    tag(c, "çok yavaş", 300, 1170, IRON, ss(2.0, 2.5, t), 34, "c")
    tag(c, "hızlı", 780, 1170, RUST_L, ss(3.0, 3.5, t), 34, "c", "Bold")

def beaker(c, x, label, salty, t, rust):
    rrect(c, x - 150, 700, 300, 420, 30, BLUE, 0.22)
    rrect(c, x - 150, 620, 300, 500, 30, CREAM, 0.6, sw=5)
    if salty:
        for k in range(10):
            u = ((t * 0.35 + k * 0.1) % 1); xx = x - 120 + (k * 53) % 240
            rrect(c, xx, lerp(720, 1090, u), 14, 14, 3, "#ffffff", 0.75 * (1 - u))
    nail(c, x, 580, 1080, 46, rust, t)
    tag(c, label, x, 1180, BLUE if not salty else CREAM, 1, 38, "c", "Bold")

def i3(c, t, d):
    beaker(c, 300, "tatlı su", False, t, 0.35 * ss(1.0, 6.0, t))
    beaker(c, 780, "tuzlu su", True, t, ss(1.0, 4.2, t))
    for k in range(4):
        u = ((t * 0.9 + k * 0.25) % 1)
        arrow(c, 620 + 40 * math.sin(k), lerp(1050, 760, u), 620 + 40 * math.sin(k), lerp(1050, 760, u) - 40, GOLD, 6, ss(1.5, 2.0, t) * math.sin(u * math.pi), 14)
    tag(c, "yükler kolay taşınır", 540, 530, GOLD, ss(2.5, 3.0, t), 38, "c", "Bold")

def layer(c, x0, w, porous, t, a0):
    rrect(c, x0, 940, w, 180, 12, IRON)
    tag(c, "demir", x0 + w / 2, 1060, "#2c1812", 1, 36, "c", "Bold")
    if porous:
        for k in range(7):
            xx = x0 + 20 + k * (w - 40) / 6
            rrect(c, xx - 26, 880 + (k % 2) * 8, 52, 60 - (k % 2) * 8, 10, RUST)
        for k in range(3):
            u = ((t * 0.55 + k / 3) % 1); xx = x0 + 20 + (k * 2 + 1) * (w - 40) / 6
            drop(c, xx, lerp(640, 960, u), 18, a0 * ss(0, 0.15, u) * (1 - ss(0.85, 1, u)))
    else:
        rrect(c, x0, 912, w, 28, 6, "#dfe6ee")
        for k in range(3):
            u = ((t * 0.55 + k / 3) % 1); xx = x0 + 60 + k * (w - 120) / 2
            yy = 640 + 240 * (1 - abs(1 - 2 * u))
            drop(c, xx, yy, 18, a0 * ss(0, 0.1, u) * (1 - ss(0.9, 1, u)))

def i4(c, t, d):
    a = ss(0.6, 1.0, t)
    layer(c, 100, 400, True, t, a)
    tag(c, "pas: gözenekli", 300, 580, RUST_L, 1, 38, "c", "Bold")
    b = ss(3.0, 3.5, t)
    c.saveLayerAlpha(None, int(255 * b))
    layer(c, 580, 400, False, t, 1)
    tag(c, "alüminyum oksit", 780, 580, CREAM, 1, 38, "c", "Bold")
    shield(c, 780, 790, 48 * pop(t, 3.4))
    c.restore()
    check(c, 300, 1180 - 10, 34 * pop(t, 2.2), ok=False)
    check(c, 780, 1180 - 10, 34 * pop(t, 4.0), ok=True)


SCENES = [
 title_scene("Demir", "neden paslanır?", "Kırmızı kabuğun sırrı", hero),
 reason_scene("NEDEN 1", "Oksijen elektron kapar", ["Demir atomları elektron verir;", "oksijen bunları alır, demirle birleşir."], i1),
 reason_scene("NEDEN 2", "Su da gerekir", ["Kuru havada pas çok yavaş oluşur;", "su ve oksijen birlikte işi hızlandırır."], i2),
 reason_scene("NEDEN 3", "Tuz hızlandırır", ["Tuzlu suda yükler kolay taşınır;", "deniz kenarında pas çabuk oluşur."], i3),
 reason_scene("NEDEN 4", "Pas koruyamaz", ["Pas gevşek ve gözeneklidir;", "su ve hava alttaki demire ulaşır."], i4),
 cards_scene("ÖZET", "Pası ne yavaşlatır?", [("Boya", "Demiri sudan ve havadan ayırır"), ("Yağ", "İnce bir koruyucu örtü"), ("Çinko kaplama", "Önce çinko aşınır")]),
 end_scene("Pas, demirin oksijenle", "yavaş birleşmesi.", hero),
]
if __name__ == "__main__":
    nb.main(SLUG, NARRATION, SCENES)
