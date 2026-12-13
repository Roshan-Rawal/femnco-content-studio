"""Photo-style post: Gemini background + FEMNCO overlay (headline, three stat cards, source)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from render import page, shoot, web, B, RED
WLOGO = (B / 'femnco-white.svg').resolve().as_uri()
X = """body{background:#0E1230;color:#fff}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,16,48,.92) 0%,rgba(12,16,48,.55) 38%,rgba(12,16,48,.25) 60%,rgba(12,16,48,.85) 80%,rgba(12,16,48,.97) 100%)}
.wl{position:absolute;left:66px;top:62px;width:362px}
.pl{position:absolute;right:72px;top:78px;height:60px;padding:0 28px;border:2px solid rgba(255,255,255,.35);background:rgba(20,26,64,.7);border-radius:12px;display:flex;align-items:center;gap:14px;font-weight:700;font-size:21px;letter-spacing:3px}
.pl i{width:14px;height:14px;border-radius:50%;background:#E8204A}
.rl{position:absolute;left:72px;top:214px;width:176px;height:9px;border-radius:5px;background:#E8204A}
.h{position:absolute;left:72px;top:262px;width:1110px;font-size:66px;line-height:1.14;font-weight:700}
.h em{font-style:normal;color:#D93A5B}
.s{font-size:25px;font-weight:400;color:#D8DCEF;margin-top:18px;line-height:1.3}
.cards{position:absolute;left:72px;right:72px;top:956px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.cd{height:118px;border:2px solid rgba(255,255,255,.22);border-radius:14px;background:rgba(14,18,50,.82);position:relative;padding:20px 20px 0 36px}
.cd:before{content:'';position:absolute;left:-2px;top:-2px;bottom:-2px;width:12px;border-radius:14px 0 0 14px;background:#8F9AD0}
.cd.r:before{background:#E8204A}
.cd b{display:block;font-size:46px;line-height:1}.cd span{display:block;font-size:18px;font-weight:700;letter-spacing:2.5px;margin-top:14px;color:#E6E8F4}
.src{position:absolute;left:72px;top:1104px;font-size:19px;color:#C5CAE2}
.ft{position:absolute;left:72px;right:72px;top:1154px;border-top:2px solid rgba(255,255,255,.25);padding-top:20px;font-size:18px;letter-spacing:2px;color:#D8DCEF}"""

def photo_post(out, bg, pill, headline, sub, cards, src, footer):
    bgu = pathlib.Path(bg).resolve().as_uri()
    html = page(f"""<div class='bg' style="background-image:url('{bgu}')"></div><div class='sh'></div>
      <img class='wl' src='{WLOGO}'><div class='pl'><i></i>{pill}</div><div class='rl'></div>
      <div class='h'>{headline}{f"<div class='s'>{sub}</div>" if sub else ''}</div>
      <div class='cards'>{''.join(f"<div class='cd{' r' if i == 0 else ''}'><b>{v}</b><span>{l}</span></div>" for i, (v, l) in enumerate(cards))}</div>
      <div class='src'>{src}</div><div class='ft'>{footer}</div>""", extra=X)
    shoot([(out, html, 1254, 1254)]); web(out)
