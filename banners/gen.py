from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json, os, sys

W, H = 1920, 460
F = "/usr/share/fonts/opentype/inter/"
f_eye = ImageFont.truetype(F + "Inter-SemiBold.otf", 26)
f_big = ImageFont.truetype(F + "InterDisplay-ExtraBold.otf", 64)
f_badge = ImageFont.truetype(F + "Inter-SemiBold.otf", 25)
ORANGE = (255, 140, 0); DARK = (22, 20, 18); CREAM = (255, 241, 224)

PHR = {
 "construccion": "Equipos que levantan tu obra",
 "compresores": "Aire comprimido para trabajar sin parar",
 "jardineria": "Tu parque y tu campo, siempre impecables",
 "generadores": "Energía donde la necesites",
 "motobombas": "Mové el agua con toda la fuerza",
 "electrobombas": "Agua cuando la necesitás",
 "soldadoras-y-consumibles": "Uniones firmes, trabajos que duran",
 "hidrolavadoras": "Limpieza a presión, resultados profesionales",
 "herramientas-electricas": "Potencia en tus manos",
 "herramientas-manuales": "Las herramientas de todos los días",
 "herramientas-a-bateria": "Libertad sin cables",
 "abrasivos": "Cortes y terminaciones precisas",
 "motores": "El corazón de tus máquinas",
 "movimiento-de-carga": "Levantá y mové más, con menos esfuerzo",
 "aparejos": "Elevación segura para cargas pesadas",
 "automotriz": "Todo para tu taller",
 "escaleras": "Llegá más alto, con seguridad",
 "aspiradoras": "Limpieza industrial sin vueltas",
 "energía-renovable": "Energía limpia para tu casa o tu campo",
 "equipos-y-accesorios-para-combustible": "Combustible bien guardado y bien trasvasado",
 "climatizacion": "El clima justo para trabajar",
 "sensitiva-y-amoladoras-de-banco": "Cortes rectos y filos a punto",
 "taladros-de-banco": "Perforaciones exactas, una tras otra",
 "tornos": "Precisión para tu taller",
 "cajas-de-herramientas": "Cada herramienta en su lugar",
 "bosch": "Calidad Bosch para profesionales",
 "adhesivos-tekbond": "Pegá con confianza",
 "pinturas-tek-bond": "Color y protección que duran",
 "candados": "Seguridad para lo que más cuidás",
 "seguridad": "Trabajá protegido",
 "limpieza": "Espacios limpios y ordenados",
 "aire-libre": "Disfrutá del aire libre",
 "rafia-y-nylon": "Protección y cobertura para tu obra",
 "repuestos": "Repuestos para que nada se detenga",
}

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def truck(d, x, y, c):
    d.rounded_rectangle([x, y + 4, x + 22, y + 20], 2, fill=c)
    d.polygon([(x + 23, y + 9), (x + 31, y + 9), (x + 35, y + 14), (x + 35, y + 20), (x + 23, y + 20)], fill=c)
    for cx in (x + 7, x + 28):
        d.ellipse([cx - 4, y + 18, cx + 4, y + 26], fill=DARK, outline=c, width=2)

def card(d, x, y, c):
    d.rounded_rectangle([x, y + 3, x + 34, y + 25], 4, outline=c, width=3)
    d.rectangle([x, y + 9, x + 34, y + 13], fill=c)
    d.rectangle([x + 5, y + 18, x + 15, y + 20], fill=c)

def make(slug, name, out):
    img = Image.new("RGB", (W, H), DARK)
    # brillo suave al centro
    glow = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(glow)
    gd.ellipse([W // 2 - 700, -260, W // 2 + 700, H + 260], fill=70)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    img = Image.composite(Image.new("RGB", (W, H), (70, 45, 15)), img, glow)
    d = ImageDraw.Draw(img, "RGBA")
    # franjas diagonales en los costados
    for side in (0, 1):
        for k in range(-6, 14):
            x0 = (k * 46) if side == 0 else (W - 420 + k * 46)
            a = 38 if side == 0 else 38
            d.polygon([(x0, H), (x0 + 20, H), (x0 + 20 + H * 0.6, 0), (x0 + H * 0.6, 0)], fill=(255, 140, 0, a))
    # fundido de franjas hacia el centro
    fade = Image.new("L", (W, H), 0); fd = ImageDraw.Draw(fade)
    fd.rectangle([380, 0, W - 380, H], fill=255); fade = fade.filter(ImageFilter.GaussianBlur(90))
    base = Image.new("RGB", (W, H), DARK)
    base = Image.composite(Image.new("RGB", (W, H), (70, 45, 15)), base, glow)
    img = Image.composite(base, img, fade)
    d = ImageDraw.Draw(img, "RGBA")
    # línea naranja inferior
    d.rectangle([0, H - 8, W, H], fill=ORANGE)
    # textos (zona segura central de ~880 px)
    maxw = 880
    eye = name.upper()
    sp = 4
    ew = sum(d.textlength(ch, font=f_eye) for ch in eye) + sp * (len(eye) - 1)
    lines = wrap(d, PHR[slug], f_big, maxw)
    lh = 74
    total = 30 + 18 + lh * len(lines) + 30 + 56
    y = (H - 8 - total) // 2
    x = (W - ew) / 2
    for ch in eye:
        d.text((x, y), ch, font=f_eye, fill=ORANGE); x += d.textlength(ch, font=f_eye) + sp
    y += 30 + 18
    for ln in lines:
        lw = d.textlength(ln, font=f_big); d.text(((W - lw) / 2, y - 6), ln, font=f_big, fill=(255, 255, 255)); y += lh
    y += 30
    b1, b2 = "Envíos a todo el país", "Hasta 12 cuotas fijas · a cotizar"
    pad, ic, gap = 22, 44, 18
    w1 = pad + ic + d.textlength(b1, font=f_badge) + pad
    w2 = pad + ic + d.textlength(b2, font=f_badge) + pad
    x = (W - (w1 + gap + w2)) / 2
    for i, (bw, txt) in enumerate(((w1, b1), (w2, b2))):
        fill = ORANGE if i == 0 else None
        d.rounded_rectangle([x, y, x + bw, y + 56], 28, fill=fill, outline=ORANGE, width=3)
        col = DARK if i == 0 else CREAM
        (truck if i == 0 else card)(d, x + pad, y + 14, col)
        d.text((x + pad + ic, y + 13), txt, font=f_badge, fill=col)
        x += bw + gap
    img.save(out, "JPEG", quality=88)

if __name__ == "__main__":
    cats = json.load(open(sys.argv[1]))
    os.makedirs("out", exist_ok=True)
    for name, slug in cats:
        make(slug, name, f"out/banner-{slug}.jpg")
    print("ok", len(cats))
