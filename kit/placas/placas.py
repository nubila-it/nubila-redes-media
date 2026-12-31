"""Placas de Nubila IT: portada/publicidad (placa), interior de carrusel (interior, par), foto TikTok (alto 1920) e historia de aviso.
  python3 placas.py piezas.json salida/   (necesita kit/ con logo-white.png, m700/m800.woff2 y rubik800.woff2)"""
import base64, io, json, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright
K = pathlib.Path("kit"); b = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
FF = "".join(f"@font-face{{font-family:{f};font-weight:{w};src:url(data:font/woff2;base64,{b(K/a)}) format('woff2')}}"
  for f, w, a in [("Rubik", 800, "rubik800.woff2"), ("Manrope", 700, "m700.woff2"), ("Manrope", 800, "m800.woff2")])
AZUL = "#0B3054"; LOGO = b(K/"logo-white.png")
P = {"celeste": ("#CFE8FA", "#0369A1", "#5CC8FF"), "manteca": ("#FBEBB5", "#A35A00", "#FFE08A"), "verde": ("#CDEFDD", "#0B7A55", "#A8F0C8"),
     "lavanda": ("#E0D8F8", "#6B46C1", "#CFC0FF"), "rosa": ("#FBDCE6", "#B0305F", "#FFB8CF")}
def foto64(p, w):
    im = Image.open(p).convert("RGB"); im = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
    s = io.BytesIO(); im.save(s, "JPEG", quality=94); return base64.b64encode(s.getvalue()).decode()
def logo(col, top): return f'<div class=a style="top:{top}px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:14px;font-weight:800;font-size:38px;color:{col}"><div style="width:69px;height:48px;background:{col};-webkit-mask:url(data:image/png;base64,{LOGO}) center/contain no-repeat"></div>Nubila IT</div>'
def html(p, out):
    t = p["tipo"]; H = p.get("alto", 1920 if t == "historia" else 1350); tt = H == 1920
    bg, ac, acf = P[p["color"]]
    css = f"<meta charset=utf-8><style>{FF}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{H}px;position:relative;overflow:hidden;font-family:Manrope;color:{AZUL};background:{bg}}}.a{{position:absolute}}.t{{left:0;right:0;text-align:center;font-family:Rubik;font-weight:800}}.t div{{white-space:nowrap;line-height:1.06;letter-spacing:-.02em;width:max-content;margin:0 auto}}</style>"
    pie = lambda c1, c2, tx, bot: f'<div class=a style="left:0;right:0;bottom:{bot}px;text-align:center"><span style="display:inline-block;background:{c1};color:{c2};border-radius:99px;padding:13px 32px;font-weight:800;font-size:30px">{tx}</span></div>'
    if t in ("foto", "pastel"):
        f = t == "foto"; col = "#fff" if f else AZUL; a = acf if f else ac; e = p.get("escala", 1)
        velo = '<div class=a style="inset:0;background:linear-gradient(180deg,rgba(5,22,44,.72) 0%,rgba(5,22,44,0) 19%,rgba(5,22,44,0) 40%,rgba(5,22,44,.72) 62%,rgba(5,20,40,.95) 100%)"></div>' if f else ""
        up = 330 if tt else 0
        s = css + f'<img class=a src="data:image/jpeg;base64,{foto64(p["imagen"],1400)}" style="inset:0;width:100%;height:100%;object-fit:cover;object-position:50% {p.get("y",50)}%;transform:scale({e});transform-origin:50% 100%">{velo}' + (f'<div class=a style="left:0;right:0;top:0;height:215px;background:linear-gradient(180deg,{bg} 62%,transparent)"></div>' if p.get("tapa") else "") + logo(col, p.get("logo_y", 150 if tt else 62))
        s += f'<div class="a t" style="bottom:{230+up}px;color:{col}"><div data-m={p.get("t1",120)}>{p["l1"]}</div><div data-m={p.get("t2",185)} style="color:{a}">{p["l2"]}</div></div>'
        if p.get("bajada"): s += f'<div class=a style="left:60px;right:60px;bottom:{152+up}px;text-align:center;font-weight:700;font-size:36px;color:{col}">{p["bajada"]}</div>'
        if not p.get("sobria"): s += pie("#fff" if f else AZUL, AZUL if f else "#fff", p.get("pie", "www.nubilait.com"), 64+up)
        return s, H
    if t == "historia":
        im = foto64(out/p["portada"], 760)
        return css + logo(AZUL, 150) + f'<div class="a t" style="top:255px"><div data-m=76>{p["l1"]}</div><div data-m=120 style="color:{ac}">{p["l2"]}</div></div><div class=a style="top:535px;left:170px;width:740px;height:{p.get("hp",925)}px;border-radius:44px;overflow:hidden;box-shadow:0 30px 70px rgba(11,48,84,.25)"><img src="data:image/jpeg;base64,{im}" style="width:100%;height:100%;object-fit:cover"></div><div class=a style="left:0;right:0;top:1530px;text-align:center;font-weight:800;font-size:44px">{p.get("bajada","Está en el perfil, miralo")}</div>', H
    top = 330 if tt else 210
    s = css + logo(AZUL, 150 if tt else 62)
    if t == "par":
        bl = lambda y, et, tx, c1, c2: f'<div class=a style="left:90px;right:90px;top:{y}px;height:420px;border-radius:48px;background:{c1};color:{c2};padding:0 60px;display:flex;flex-direction:column;justify-content:center;box-shadow:0 20px 50px rgba(11,48,84,.10)"><div style="font-weight:800;font-size:38px;opacity:.75;margin-bottom:18px">{et}</div><div style="font-family:Rubik;font-weight:800;font-size:74px;line-height:1.08;letter-spacing:-.02em">{tx}</div></div>'
        s += bl(195, "Se va", p["va"], "#fff", AZUL) + bl(650, "Se queda", p["queda"], ac, "#fff")
    else:
        n = f'<div style="font-family:Rubik;font-weight:800;font-size:64px;color:#fff;background:{ac};width:120px;height:120px;border-radius:60px;display:flex;align-items:center;justify-content:center;margin:0 auto 46px">{p["n"]}</div>' if p.get("n") else ""
        s += f'<div class=a style="left:90px;right:90px;top:{top}px;bottom:{520 if tt else 210}px;border-radius:56px;background:#fff;box-shadow:0 24px 60px rgba(11,48,84,.12);padding:60px;display:flex;flex-direction:column;justify-content:center;text-align:center">{n}<div style="font-family:Rubik;font-weight:800;font-size:{p.get("t",92)}px;line-height:1.08;letter-spacing:-.02em;color:{ac};margin-bottom:40px">{p["titulo"]}</div><div style="font-weight:700;font-size:{52 if tt else 48}px;line-height:1.35">{p["texto"]}</div></div>'
    if not tt: s += pie(AZUL, "#fff", p.get("pie", "Deslizá →"), 64)
    if p.get("fuente"): s += f'<div class=a style="left:0;right:0;bottom:148px;text-align:center;font-weight:700;font-size:26px">{p["fuente"]}</div>'
    return s, H
AJ = """()=>document.querySelectorAll('.t div').forEach(e=>{let s=+e.dataset.m;e.style.fontSize=s+'px';const k=e.getBoundingClientRect().width;if(k>870)e.style.fontSize=s*870/k+'px'})"""
if __name__ == "__main__":
    out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); solo = sys.argv[3:]
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page()
        for p in json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")):
            if solo and not any(p["id"].startswith(x) for x in solo): continue
            h, H = html(p, out); pg.set_viewport_size({"width": 1080, "height": H}); pg.set_content(h); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(250); pg.evaluate(AJ)
            pg.screenshot(path=str(out/f"{p['id']}.jpg"), type="jpeg", quality=92)
        br.close()
