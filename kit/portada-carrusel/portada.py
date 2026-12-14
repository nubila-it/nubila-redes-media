"""Portada de carrusel de Nubila IT: foto realista + título clickbait (regla del 14/12/2026).

Arma dos imágenes por carrusel:
  <id>-portada.jpg   1080x1350, va como PRIMER ítem del carrusel
  <id>-historia.jpg  1080x1920, historia de aviso «NUEVO EN EL FEED» con esa portada

Uso:
  python3 portada.py piezas.json salida/
piezas.json = [{"id": "c-1214-pov-memes", "foto": "fotos/1.png", "chip": "HUMOR EMPRENDEDOR",
                "titulo": "SI TENÉS UN NEGOCIO, ESTO TE PASÓ <b>HOY</b>"}, ...]
  - foto: imagen realista 4:5 (Higgsfield, modelo auto, aspect_ratio 4:5), sin texto ni logos.
  - titulo: en MAYÚSCULAS, máx. ~10 palabras; 1 a 3 palabras clave entre <b>...</b> (van en amarillo,
    misma fuente). Usá &nbsp; para que la palabra resaltada no quede sola en una línea (ej. 1&nbsp;ESTRELLA).
Necesita Playwright con Chromium (python) y las fuentes/logo de ../ (kit del repo).
"""
import base64
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

K = pathlib.Path(__file__).resolve().parent.parent


def b64(p):
    return base64.b64encode(pathlib.Path(p).read_bytes()).decode()


FONTS = "".join(
    f"@font-face{{font-family:Manrope;font-weight:{w};src:url(data:font/woff2;base64,{b64(K / f'm{w}.woff2')}) format('woff2')}}"
    for w in (600, 700, 800))
LOGO = b64(K / "logo-white.png")
BASE = (f'<meta charset="utf-8"><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}'
        "body{font-family:Manrope;color:#fff}b{color:#FFC83D;font-weight:800}</style>")


def portada(p, base_dir):
    foto = b64(base_dir / p["foto"])
    return BASE + f"""<div style="position:relative;width:1080px;height:1350px;overflow:hidden;background:#0B3054">
<img src="data:image/png;base64,{foto}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,48,84,.55) 0%,rgba(11,48,84,0) 18%,rgba(11,48,84,0) 38%,rgba(8,30,56,.82) 60%,rgba(8,26,48,.97) 100%)"></div>
<div style="position:absolute;top:56px;left:60px;padding:14px 26px;border-radius:999px;background:rgba(3,105,161,.78);border:2px solid rgba(255,255,255,.35);font-weight:800;font-size:28px;letter-spacing:2px">{p['chip']}</div>
<div style="position:absolute;top:60px;right:60px;display:flex;align-items:center;gap:14px;font-weight:800;font-size:38px;text-shadow:0 2px 12px rgba(0,0,0,.4)"><img src="data:image/png;base64,{LOGO}" style="height:50px">Nubila IT</div>
<div style="position:absolute;left:60px;right:60px;bottom:170px;font-weight:800;font-size:96px;line-height:1.02;letter-spacing:-1.5px;text-shadow:0 4px 24px rgba(0,0,0,.55)">{p['titulo']}</div>
<div style="position:absolute;left:60px;bottom:72px;font-weight:700;font-size:30px;opacity:.9">www.nubilait.com</div>
<div style="position:absolute;right:60px;bottom:58px;padding:16px 30px;border-radius:999px;background:#fff;color:#0B3054;font-weight:800;font-size:32px">Deslizá →</div>
</div>"""


def historia(portada_png):
    return BASE + f"""<div style="position:relative;width:1080px;height:1920px;overflow:hidden;background:linear-gradient(180deg,#0B3054 0%,#0F6A9E 100%)">
<div style="position:absolute;top:150px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px;font-weight:800;font-size:46px"><img src="data:image/png;base64,{LOGO}" style="height:60px">Nubila IT</div>
<div style="position:absolute;top:270px;left:50%;transform:translateX(-50%);padding:16px 34px;border-radius:999px;background:rgba(3,105,161,.85);border:2px solid rgba(255,255,255,.35);font-weight:800;font-size:34px;letter-spacing:3px;white-space:nowrap">NUEVO EN EL FEED</div>
<img src="data:image/png;base64,{portada_png}" style="position:absolute;top:390px;left:120px;width:840px;height:1050px;border-radius:36px;box-shadow:0 30px 80px rgba(0,0,0,.5);border:3px solid rgba(255,255,255,.4)">
<div style="position:absolute;top:1500px;left:80px;right:80px;text-align:center;font-weight:800;font-size:52px;line-height:1.15">Deslizá el carrusel en el feed</div>
<div style="position:absolute;top:1590px;left:0;right:0;text-align:center;font-weight:700;font-size:34px;opacity:.85">www.nubilait.com</div>
</div>"""


def main(spec, salida):
    spec = pathlib.Path(spec)
    out = pathlib.Path(salida)
    out.mkdir(parents=True, exist_ok=True)
    piezas = json.loads(spec.read_text(encoding="utf-8"))
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        pg = nav.new_page()
        for p in piezas:
            pg.set_viewport_size({"width": 1080, "height": 1350})
            pg.set_content(portada(p, spec.parent))
            pg.wait_for_timeout(400)
            png = out / f"{p['id']}-portada.png"
            pg.screenshot(path=str(png), clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
            pg.screenshot(path=str(out / f"{p['id']}-portada.jpg"), type="jpeg", quality=92,
                          clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
            pg.set_viewport_size({"width": 1080, "height": 1920})
            pg.set_content(historia(b64(png)))
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(out / f"{p['id']}-historia.jpg"), type="jpeg", quality=92,
                          clip={"x": 0, "y": 0, "width": 1080, "height": 1920})
            print("ok", p["id"])
        nav.close()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
