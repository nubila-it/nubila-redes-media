"""TikTok estilo C (chat POV) con el estilo del feed de Nubila IT: fondo pastel, tarjeta blanca, títulos en Rubik 800.
Reemplaza a c1b-cliente-2am/chat_pov.py (fondo negro y amarillo: estilo viejo, no usar).
  python chat_pov.py <guion.json> <audio (final.mp4 de C1b o audio.m4a)> <salida.mp4>
  python chat_pov.py <guion.json> --portada <portada.jpg> [imagen 9:16]
  python chat_pov.py <guion.json> --cuadro <segundos> <salida.png>
guion.json: DUR, FIN, NOMBRE, PASTELES (chat, carteles..., cierre), GANCHO [chica, grande], MSGS [t, in|out, [líneas], hora],
TIPEO [desde, hasta, texto], ESCRIBE [desde, hasta], CARTEL [desde, hasta, [chica, grande], bajada], CIERRE [chica, grande, [líneas]], PORTADA [chica, grande], GLOBO [líneas del mensaje de la portada]."""
import json, subprocess, sys
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
FD = Path(__file__).resolve().parent.parent / 'fuentes'
W, H, FPS = 1080, 1920, 30
AZUL, BL, GR = (11, 48, 84), (255, 255, 255), (108, 128, 146)
PASTEL = {'celeste': ('#CFE8FA', '#0369A1'), 'manteca': ('#FBEBB5', '#A35A00'), 'verde': ('#CDEFDD', '#0B7A55'),
          'lavanda': ('#E0D8F8', '#6B46C1'), 'rosa': ('#FBDCE6', '#B0305F')}
rgb = lambda s: tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
G = json.load(open(sys.argv[1], encoding='utf-8'))
clamp = lambda x: max(0., min(1., x))
ease = lambda x: 1 - (1 - clamp(x)) ** 3
def rebote(x):
    x = clamp(x); return 1 + 2.4 * (x - 1) ** 3 + 1.4 * (x - 1) ** 2
@lru_cache(None)
def M(n, w=700):
    f = ImageFont.truetype(str(FD / 'Manrope-VF.ttf'), n); f.set_variation_by_axes([w]); return f
@lru_cache(None)
def R(n): return ImageFont.truetype(str(FD / 'Rubik-800.ttf'), n)
def ajustar(txt, n, ancho=920):
    while R(n).getlength(txt) > ancho: n -= 2
    return n
@lru_cache(None)
def titulo(chica, grande, acento, n1=88, n2=150):
    """Dos líneas centradas: la primera más chica en azul, la segunda más grande y en color."""
    n1, n2 = ajustar(chica, n1), ajustar(grande, n2); h = int(n1 * 1.12 + n2 * 1.25)
    c = Image.new('RGBA', (W, h), acento + (0,)); d = ImageDraw.Draw(c)
    d.text((W / 2, n1 * .55), chica, font=R(n1), fill=AZUL, anchor='mm')
    d.text((W / 2, n1 * 1.12 + n2 * .55), grande, font=R(n2), fill=acento, anchor='mm'); return c
def pegar(im, capa, cx, cy, e=1., o=1.):
    if e != 1: capa = capa.resize((max(1, int(capa.width * e)), max(1, int(capa.height * e))), Image.BILINEAR)
    if o < 1: capa = capa.copy(); capa.putalpha(capa.getchannel('A').point(lambda v: int(v * o)))
    im.paste(capa, (int(cx - capa.width / 2), int(cy - capa.height / 2)), capa)
def caja(w, h, r, color, s=2):
    b = Image.new('RGBA', (w * s, h * s), color + (0,)); ImageDraw.Draw(b).rounded_rectangle((0, 0, w * s - 1, h * s - 1), r * s, fill=color + (255,))
    return b.resize((w, h), Image.LANCZOS)
CX0, CX1, CY0, CY1 = 60, 1020, 560, 1590   # tarjeta del chat; los textos quedan fuera de la columna de botones de TikTok
@lru_cache(None)
def base():
    """Fondo pastel + tarjeta blanca del chat con sombra: se dibuja una sola vez."""
    p, ac = map(rgb, PASTEL[G['PASTELES'][0]]); im = Image.new('RGB', (W, H), p)
    s = Image.new('L', (W // 4, H // 4), 0); ImageDraw.Draw(s).rounded_rectangle((CX0 // 4, (CY0 + 24) // 4, CX1 // 4, (CY1 + 24) // 4), 12, fill=46)
    s = s.filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BICUBIC); im.paste(AZUL, (0, 0), s)
    c = caja(CX1 - CX0, CY1 - CY0, 48, BL); im.paste(c, (CX0, CY0), c)
    d = ImageDraw.Draw(im); a = caja(92, 92, 46, ac); im.paste(a, (CX0 + 36, CY0 + 30), a)
    d.text((CX0 + 82, CY0 + 75), G.get('INICIAL', G['NOMBRE'][0]), font=R(50), fill=BL, anchor='mm')
    d.text((CX0 + 152, CY0 + 54), G['NOMBRE'], font=M(44, 800), fill=AZUL, anchor='lm')
    d.line((CX0, CY0 + 150, CX1, CY0 + 150), fill=(228, 235, 241), width=2)
    i = caja(CX1 - CX0 - 72, 92, 46, (240, 244, 248)); im.paste(i, (CX0 + 36, CY1 - 122), i); return im
@lru_cache(None)
def burbuja(k):
    _, lado, ls, hora = G['MSGS'][k]; f = M(47, 700); p, ac = map(rgb, PASTEL[G['PASTELES'][0]])
    w = max(int(max(f.getlength(l) for l in ls)) + 68, 250); h = 60 * len(ls) + 78
    b = caja(w, h, 34, (240, 244, 248) if lado == 'in' else p); d = ImageDraw.Draw(b)
    for i, l in enumerate(ls): d.text((34, 20 + 60 * i), l, font=f, fill=AZUL)
    d.text((w - 30, h - 16), hora, font=M(27, 600), fill=GR, anchor='rs'); return b
def chat(t):
    im = base().copy(); d = ImageDraw.Draw(im)
    esc = any(a <= t < b for a, b in G['ESCRIBE'])
    d.text((CX0 + 152, CY0 + 104), 'escribiendo...' if esc else 'en línea', font=M(32, 600), fill=GR, anchor='lm')
    arriba, abajo = CY0 + 152, CY1 - 146
    zona = im.crop((CX0, arriba, CX1, abajo)); y = abajo - arriba
    for k, m in reversed([(k, m) for k, m in enumerate(G['MSGS']) if t >= m[0]]):
        p = ease((t - m[0]) / .35) if m[0] else 1; b = burbuja(k); y -= int((b.height + 20) * p)
        x = 32 if m[1] == 'in' else CX1 - CX0 - 80 - b.width
        pegar(zona, b, x + b.width / 2, y + b.height / 2, rebote((t - m[0]) / .35) if m[0] else 1, p)
    im.paste(zona, (CX0, arriba)); d = ImageDraw.Draw(im)
    txt = next((s[:int(len(s) * clamp((t - a) / (b - a - .1)))] + '|' for a, b, s in G['TIPEO'] if a <= t < b), None)
    d.text((CX0 + 76, CY1 - 76), txt or 'Mensaje', font=M(42, 600), fill=AZUL if txt else GR, anchor='lm')
    c = titulo(*G['GANCHO'], rgb(PASTEL[G['PASTELES'][0]][1])); pegar(im, c, W / 2, 400, 1 + .02 * (t % 5) / 5); return im
def pantalla(pastel, chica, grande, bajada, u, firma=False):
    p, ac = map(rgb, PASTEL[pastel]); im = Image.new('RGB', (W, H), p); d = ImageDraw.Draw(im)
    c = titulo(chica, grande, ac, 104, 190); pegar(im, c, W / 2, 790, rebote(u / .3) * (1 + .02 * u), clamp(u / .1))
    o = ease((u - .5) / .25) if not firma else ease((u - .3) / .25); y = 1010
    mez = lambda col: tuple(int(a + (b - a) * o) for a, b in zip(p, col))
    for i, l in enumerate(bajada): d.text((W / 2, y + 74 * i), l, font=M(54, 800), fill=mez(AZUL), anchor='mm')
    if firma: d.text((W / 2, y + 74 * len(bajada) + 70), '@nubilait · www.nubilait.com', font=M(42, 800), fill=mez(ac), anchor='mm')
    return im
def frame(t):
    if t >= G['FIN']: return pantalla(G['PASTELES'][-1], *G['CIERRE'], t - G['FIN'], True)
    for i, (a, b, ls, sub) in enumerate(G['CARTEL']):
        if a <= t < b:
            u = t - a; im = pantalla(G['PASTELES'][1 + i % max(1, len(G['PASTELES']) - 2)], ls[0], ls[1], sub, u)
            if u < .15:   # entra deslizando desde abajo
                f = chat(t); f.paste(im, (0, int(H * (1 - ease(u / .15))))); return f
            return im
    return chat(t)
def portada(sal, img=None):
    """Sin imagen: el único objeto es un globo de mensaje grande y legible (GLOBO del guion). Con imagen: foto o pastel 9:16."""
    p, ac = map(rgb, PASTEL[G['PASTELES'][0]])
    if img: im = ImageOps.fit(Image.open(img).convert('RGB'), (W, H))
    else:
        im = Image.new('RGB', (W, H), p); f = M(84, 800); ls = G['GLOBO']; w = int(max(map(f.getlength, ls))) + 150; h = 108 * len(ls) + 120
        g = Image.new('L', (W * 2, H * 2), 0); d = ImageDraw.Draw(g); x, y = W - w, 1520 - h * 2
        d.rounded_rectangle((x, y, x + w * 2, 1520), 140, fill=255); d.polygon([(x + 130, 1470), (x + 330, 1470), (x + 110, 1620)], fill=255); g = g.resize((W, H), Image.LANCZOS)
        s = g.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BICUBIC).point(lambda v: v * 46 // 255)
        im.paste(AZUL, (0, 28), s); im.paste(BL, (0, 0), g); d = ImageDraw.Draw(im)
        for i, l in enumerate(ls): d.text((W / 2, 760 - h + 114 + 108 * i), l, font=f, fill=AZUL, anchor='mm')
    c = titulo(*G['PORTADA'], ac, 120, 200); pegar(im, c, W / 2, 1090)
    l = Image.open(FD / 'logo-white.png').convert('RGBA').getchannel('A'); l = ImageOps.contain(l, (69, 48))
    n = int(M(38, 800).getlength('Nubila IT')); x = (W - l.width - 14 - n) // 2
    im.paste(AZUL, (x, 1330 - l.height // 2), l); ImageDraw.Draw(im).text((x + l.width + 14, 1330), 'Nubila IT', font=M(38, 800), fill=AZUL, anchor='lm')
    im.save(sal, quality=93)
def crudo(i): return frame(i / FPS).tobytes()
if __name__ == '__main__':
    if sys.argv[2] == '--portada': portada(*sys.argv[3:5])
    elif sys.argv[2] == '--cuadro': frame(float(sys.argv[3])).save(sys.argv[4])
    else:
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', sys.argv[2],
            '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-shortest', '-movflags', '+faststart', sys.argv[3]], stdin=subprocess.PIPE)
        with Pool() as pool:
            for b in pool.imap(crudo, range(round(G['DUR'] * FPS)), 8): p.stdin.write(b)
        p.stdin.close(); assert p.wait() == 0
