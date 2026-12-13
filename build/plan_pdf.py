"""Build the downloadable monthly content plan PDF for each month."""
import json, pathlib, html, datetime
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

B = pathlib.Path(__file__).parent
ROOT = B.parent
LOGO = (ROOT / 'assets/logo-colour.png').resolve().as_uri()
NAVY, RED = '#1F2A5C', '#E8204A'
e = lambda s: html.escape(s or '')
def web(p):
    p = p.replace('/posts/', '/posts/web/').replace('.png', '.jpg')
    return (ROOT / p).resolve().as_uri()
def d(iso, long=False):
    x = datetime.date.fromisoformat(iso)
    return x.strftime('%a %-d %b') if not long else x.strftime('%A %-d %B %Y')

CSS = f"""@page{{size:A4;margin:16mm 15mm 18mm}}
*{{box-sizing:border-box}}body{{font-family:'Inter','DejaVu Sans',sans-serif;color:#1D2433;font-size:10.5pt;line-height:1.5;margin:0}}
.pg{{page-break-after:always}}.pg:last-child{{page-break-after:auto}}
.kick{{font-size:8.5pt;letter-spacing:3px;font-weight:700;color:{RED};text-transform:uppercase}}
h1{{font-family:'Lora',serif;color:{NAVY};font-size:24pt;margin:4px 0 6px}}
h2{{font-family:'Lora',serif;color:{NAVY};font-size:16pt;margin:4px 0 4px}}
.sub{{color:#5F6680;margin:0 0 14px}}
table.ov{{width:100%;border-collapse:collapse;margin-top:10px}}
.ov th{{text-align:left;font-size:8.5pt;text-transform:uppercase;letter-spacing:1px;color:#5F6680;border-bottom:2px solid #E3E5EE;padding:7px 8px}}
.ov td{{border-bottom:1px solid #E3E5EE;padding:8px;vertical-align:top}}
.ov td.n{{font-weight:700;color:{RED};width:26px}}
.note{{background:#F2F3F8;border-left:5px solid {RED};border-radius:6px;padding:12px 14px;margin-top:16px}}
.hd{{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:2px solid {NAVY};padding-bottom:8px;margin-bottom:12px}}
.num{{font-size:30pt;font-weight:700;color:{RED};line-height:1}}
.when{{text-align:right;font-weight:600;color:{NAVY}}}.when span{{display:block;font-weight:400;color:#5F6680;font-size:9.5pt}}
.who{{display:flex;gap:10px;align-items:center;margin-bottom:10px}}.av{{width:34px;height:34px;border-radius:50%;background:{NAVY};color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:10pt}}
.who b{{display:block;color:{NAVY}}}.who small{{color:#5F6680}}
.two{{display:grid;grid-template-columns:1.25fr 1fr;gap:16px;align-items:start}}
.cap{{white-space:pre-wrap;font-size:10pt;background:#F7F8FB;border:1px solid #E3E5EE;border-radius:8px;padding:12px 14px}}
.img{{width:100%;border-radius:8px;border:1px solid #E3E5EE}}
.grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:10px}}.grid img{{width:100%;border-radius:6px;border:1px solid #E3E5EE}}
table.sc{{width:100%;border-collapse:collapse;margin-top:10px;font-size:9pt}}.sc th{{background:#F2F3F8;text-align:left;padding:6px 8px;color:{NAVY}}}.sc td{{border-top:1px solid #E3E5EE;padding:6px 8px;vertical-align:top}}
.chk{{background:#FFF8E6;border:1px solid #F2DFA8;border-radius:6px;padding:8px 10px;margin-top:10px;font-size:9.5pt}}
.nl p{{margin:0 0 8px}}.nl .h{{font-weight:700;color:{NAVY};margin-top:10px}}
.cover{{height:255mm;display:flex;flex-direction:column}}
.cover .top{{display:flex;justify-content:space-between;align-items:flex-start}}
.cover .for{{text-align:right;font-size:9.5pt;color:#5F6680}}.cover .for b{{display:block;letter-spacing:3px;color:{NAVY};font-size:8.5pt}}
.cover .mid{{margin-top:70mm}}.cover h1{{font-size:40pt;margin:10px 0}}
.chips{{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}}.chips span{{border:1.5px solid #E3E5EE;border-radius:20px;padding:5px 12px;font-size:9.5pt;font-weight:600;color:{NAVY}}}
.theme{{margin-top:22px;background:{NAVY};color:#fff;border-radius:10px;padding:16px 20px}}.theme .kick{{color:#F06A86}}.theme div:last-child{{font-family:'Lora',serif;font-size:18pt;margin-top:4px}}
.cover .bot{{margin-top:auto;display:flex;justify-content:space-between;font-size:9.5pt;color:#5F6680;border-top:2px solid #E3E5EE;padding-top:10px}}
"""
FONTS = (ROOT / 'assets/fonts').resolve().as_uri()
FONTCSS = (f"@font-face{{font-family:'Inter';font-weight:400;src:url('{FONTS}/Inter-Regular.otf')}}"
           f"@font-face{{font-family:'Inter';font-weight:600;src:url('{FONTS}/Inter-SemiBold.otf')}}"
           f"@font-face{{font-family:'Inter';font-weight:700;src:url('{FONTS}/Inter-Bold.otf')}}"
           f"@font-face{{font-family:'Lora';font-weight:400 700;src:url('{FONTS}/Lora-Variable.ttf')}}")

def kind(p):
    f = p['format'].lower()
    return 'LinkedIn video' if 'video' in f else 'LinkedIn carousel' if 'carousel' in f else 'LinkedIn post'

def post_page(i, p):
    who = ("<div class='who'><div class='av'>HJ</div><div><b>Hardik Joshi</b><small>FEMNCO Engineering Pvt. Ltd.</small></div></div>"
           if 'Hardik' in (p.get('where') or '') else
           "<div class='who'><div class='av'>F</div><div><b>FEMNCO Engineering Pvt. Ltd.</b><small>Company page</small></div></div>")
    top = f"<div class='hd'><div><div class='kick'>{kind(p)}</div><div class='num'>{i}</div></div><div class='when'>{d(p['date'])} · {e(p['time'])}<span>{e(p.get('where'))}</span></div></div>"
    checks = ''.join(f"<div class='chk'>Before posting: {e(c)}</div>" for c in p.get('checks', []))
    if len(p['images']) > 1:
        body = f"{who}<div class='cap'>{e(p['caption'])}</div><div class='kick' style='margin-top:14px'>The carousel ({len(p['images'])} slides, uploaded as a PDF)</div><div class='grid'>{''.join(f'<img src={web(x)}>' for x in p['images'])}</div>"
    else:
        body = f"<div class='two'><div>{who}<div class='cap'>{e(p['caption'])}</div></div><div><img class='img' src='{web(p['images'][0])}'></div></div>"
    if p.get('script'):
        body += "<div class='kick' style='margin-top:14px'>The video</div><table class='sc'><tr><th>Time</th><th>What you see</th><th>Voiceover</th></tr>" + ''.join(f"<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>" for a, b, c in p['script']) + "</table>"
    return f"<div class='pg'>{top}<h2>{e(p['title'])}</h2>{body}{checks}</div>"

def nl_page(nl):
    paras = ''
    for para in nl['body'].split('\n\n'):
        lines = para.split('\n')
        if len(lines) > 1 and len(lines[0]) < 80 and not lines[0].endswith('.'):
            paras += f"<p class='h'>{e(lines[0])}</p><p>{'<br>'.join(e(l) for l in lines[1:])}</p>"
        else:
            paras += f"<p>{'<br>'.join(e(l) for l in lines)}</p>"
    src = ('<p style="font-size:9pt;color:#5F6680;margin-top:10px">Sources: ' + ' · '.join(e(s['label']) for s in nl['sources']) + '</p>') if nl.get('sources') else ''
    reshare = f"<div class='chk'><b>Reshare from Hardik's profile:</b><br><span style='white-space:pre-wrap'>{e(nl['reshare'])}</span></div>" if nl.get('reshare') else ''
    return (f"<div class='pg nl'><div class='hd'><div><div class='kick'>Newsletter · {e(nl['edition'])}</div><h2 style='margin:2px 0 0'>{e(nl['name'])}</h2></div><div class='when'>{d(nl['date'])} · {e(nl['time'])}<span>From the FEMNCO page</span></div></div>"
            f"<img class='img' src='{(ROOT / nl['cover']).resolve().as_uri()}' style='margin-bottom:12px'><h2>{e(nl['title'])}</h2>{paras}{src}"
            f"<table class='ov'><tr><td style='width:120px;font-weight:600'>Email subject</td><td>{e(nl['email']['subject'])}</td></tr><tr><td style='font-weight:600'>Preview line</td><td>{e(nl['email']['preview'])}</td></tr><tr><td style='font-weight:600'>Website</td><td>Published as this month's blog on femnco.com on the same day.</td></tr></table>{reshare}</div>")

def build(m):
    posts, nl = m['posts'], m['newsletter']
    fmts = [p['format'].lower() for p in posts]
    chips = [f"{len(posts)} LinkedIn posts"] + ([f"{sum('video' in f for f in fmts)} video"] if any('video' in f for f in fmts) else []) + ([f"{sum('carousel' in f for f in fmts)} carousel"] if any('carousel' in f for f in fmts) else []) + [f"FEMNCO Insights {nl['edition']}"]
    first = min(p['date'] for p in posts)
    cover = f"""<div class='cover'><div class='top'><img src='{LOGO}' style='width:58mm'><div class='for'><b>FOR HARDIK JOSHI</b>FEMNCO Engineering</div></div>
      <div class='mid'><div class='kick'>LinkedIn content plan</div><h1>{e(m['label'])}</h1><div style='font-size:12pt;color:#5F6680;max-width:150mm'>{e(m['note'])}</div>
      <div class='chips'>{''.join(f'<span>{c}</span>' for c in chips)}</div>
      <div class='theme'><div class='kick'>Theme of the month</div><div>{e(m['theme'])}</div></div></div>
      <div class='bot'><div>Prepared by<br><b style='color:{NAVY}'>Exposit Immersive Solutions Pvt. Ltd.</b></div><div style='text-align:right'>Roshan Rawal<br>roshan@expositarvr.com · +91 76230 72273</div></div></div>"""
    rows = sorted([(p['date'], str(i + 1), p['title'], p.get('where', '').replace('From ', '').replace("'s profile", '').replace('the FEMNCO page', 'FEMNCO page')) for i, p in enumerate(posts)]
                  + [(nl['date'], 'N', f"Newsletter: {nl['title']} (LinkedIn + email + website)", 'FEMNCO page')])
    ov = f"""<div class='pg'><div class='kick'>{e(m['label'])} · Theme: {e(m['theme'])}</div><h1>What's going out this month</h1>
      <p class='sub'>{len(posts)} LinkedIn posts and {e(nl['name'])} {e(nl['edition'])}. Everything is written and ready to schedule.</p>
      <table class='ov'><tr><th>#</th><th>Date</th><th>Post</th><th>Posted from</th></tr>{''.join(f"<tr><td class='n'>{n}</td><td style='white-space:nowrap'>{d(dt)}</td><td>{e(t)}</td><td>{e(w)}</td></tr>" for dt, n, t, w in rows)}</table>
      <div class='note'>Posts from Hardik's profile are reshared by the FEMNCO page. Share each post in 4 to 5 steel industry groups right after posting, and reply to comments in the first hour.<br><br>If it all looks good, just reply "Good to go". For any change, mention the post number and the change.</div></div>"""
    pages = ov + ''.join(post_page(i + 1, p) for i, p in enumerate(posts)) + nl_page(nl)
    out = ROOT / m['plan_pdf']
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page()
        foot = f"<div style='font-size:7.5pt;color:#5F6680;width:100%;padding:0 15mm;display:flex;justify-content:space-between;font-family:DejaVu Sans'><span>FEMNCO · {e(m['label'])} LinkedIn content plan · Prepared by Exposit</span><span>Page <span class='pageNumber'></span> of <span class='totalPages'></span></span></div>"
        for name, body, footer in (('c', cover, False), ('b', pages, True)):
            f = B / f'tmp_{name}.html'
            f.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{FONTCSS}{CSS}</style></head><body>{body}</body></html>")
            pg.goto(f.resolve().as_uri(), wait_until='networkidle')
            pg.pdf(path=str(B / f'tmp_{name}.pdf'), format='A4', print_background=True, display_header_footer=footer,
                   header_template='<span></span>', footer_template=foot, margin={'top': '16mm', 'bottom': '18mm', 'left': '15mm', 'right': '15mm'})
            f.unlink()
        br.close()
    w = PdfWriter()
    for name in ('c', 'b'):
        for p in PdfReader(B / f'tmp_{name}.pdf').pages: w.add_page(p)
        (B / f'tmp_{name}.pdf').unlink()
    w.write(out)
    print(out, len(w.pages), 'pages', round(out.stat().st_size / 1e6, 1), 'MB')

if __name__ == '__main__':
    for m in json.load(open(B / 'months.json')).values():
        build(m)
