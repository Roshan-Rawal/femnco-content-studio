"""Render FEMNCO post images (1254x1254) and newsletter covers (1920x1080) from HTML."""
import sys, pathlib
from playwright.sync_api import sync_playwright

B = pathlib.Path(__file__).parent
LOGO = (B / 'logo-colour.png').resolve().as_uri()
LOGOW = (B / 'logo-white.png').resolve().as_uri()
NAVY, RED = '#1F2A5C', '#E8204A'

CSS = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1254px;height:1254px;background:#fff;font-family:'DejaVu Sans',sans-serif;color:{NAVY};position:relative;overflow:hidden}}
.logo{{position:absolute;left:66px;top:62px;width:402px}}
.pill{{position:absolute;right:74px;top:84px;height:64px;padding:0 30px;border:2px solid #E3E5EE;background:#F5F6FA;border-radius:14px;display:flex;align-items:center;gap:14px;font-weight:700;font-size:21px;letter-spacing:2px}}
.pill i{{width:15px;height:15px;border-radius:50%;background:{RED}}}
.rule{{position:absolute;left:72px;right:72px;top:226px;height:9px;border-radius:5px;background:{NAVY}}}
.rule:before{{content:'';position:absolute;left:0;top:0;bottom:0;width:176px;background:{RED};border-radius:5px 0 0 5px}}
.foot{{position:absolute;left:72px;right:72px;top:1114px;border-top:2px solid #E3E5EE;padding-top:22px;font-size:17px;letter-spacing:1.5px;color:#5A6287}}
.mini{{position:absolute;right:72px;top:1185px;width:111px;height:9px;border-radius:5px;background:{NAVY}}}
.mini:before{{content:'';position:absolute;left:0;top:0;bottom:0;width:46px;background:{RED};border-radius:5px 0 0 5px}}
h1{{font-size:62px;line-height:1.08;font-weight:700}}
.sub{{font-size:23px;color:#5A6287;margin-top:14px}}
.src{{position:absolute;left:72px;top:1040px;font-size:19px;color:#5A6287}}
.card{{border:2px solid #E3E5EE;border-radius:18px;position:relative;padding:34px 30px 30px 48px;background:#fff}}
.card:before{{content:'';position:absolute;left:-2px;top:-2px;bottom:-2px;width:16px;border-radius:18px 0 0 18px;background:{RED}}}
.card.n:before{{background:{NAVY}}}
.big{{font-size:88px;font-weight:700;line-height:1}}
.lab{{font-size:21px;font-weight:700;letter-spacing:2px;margin-top:22px}}
.note{{font-size:21px;color:#5A6287;margin-top:10px}}
.box{{background:#F2F3F8;border-radius:22px;position:relative;padding:34px 40px 34px 64px}}
.box:before{{content:'';position:absolute;left:0;top:0;bottom:0;width:18px;background:{RED};border-radius:22px 0 0 22px}}
.kick{{font-size:20px;font-weight:700;letter-spacing:3px;color:#8A90AE}}
.tags{{display:flex;flex-wrap:wrap;gap:16px;margin-top:20px}}
.tags span{{background:#fff;border:2px solid #E3E5EE;border-radius:12px;padding:14px 22px;font-size:25px;font-weight:700}}
.panel{{position:absolute;right:16px;top:268px;width:564px;height:788px;border-radius:26px;background:linear-gradient(160deg,#22306A,#151C4B);color:#fff;overflow:hidden}}
.panel:after{{content:'';position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);background-size:44px 44px}}
.panel>*{{position:relative;z-index:1}}
"""

def page(body, w=1254, h=1254, extra=''):
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}{extra}body{{width:{w}px;height:{h}px}}</style></head><body>{body}</body></html>"

def frame(pill, footer, inner, src=''):
    return (f"<img class='logo' src='{LOGO}'><div class='pill'><i></i>{pill}</div><div class='rule'></div>"
            f"{inner}{f'<div class=src>{src}</div>' if src else ''}<div class='foot'>{footer}</div><div class='mini'></div>")

def shoot(items):
    with sync_playwright() as p:
        br = p.chromium.launch()
        for path, html, w, h in items:
            pg = br.new_page(viewport={'width': w, 'height': h})
            hp = B / 'tmp.html'; hp.write_text(html)
            pg.goto(hp.resolve().as_uri(), wait_until='load')
            pg.screenshot(path=str(path))
            pg.close()
            print('rendered', path)
        br.close()

def to_pdf(pngs, out):
    from PIL import Image
    ims = [Image.open(x).convert('RGB') for x in pngs]
    ims[0].save(out, save_all=True, append_images=ims[1:], resolution=150)

def web(png):
    from PIL import Image
    png = pathlib.Path(png)
    out = png.parent / 'web' / (png.stem + '.jpg')
    out.parent.mkdir(exist_ok=True)
    im = Image.open(png).convert('RGB')
    if im.width > 1100:
        im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
    im.save(out, quality=84)
