"""Monthly LinkedIn performance report PDF (for Roshan)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from plan_pdf import CSS, FONTCSS, LOGO, NAVY, RED, e, B, ROOT
from playwright.sync_api import sync_playwright

R = dict(
 month='November 2026', measured='13 December 2026', out='FEMNCO_LinkedIn_Performance_Report_November_2026.pdf',
 summary="November was the first month of FEMNCO's new LinkedIn plan: 6 planned posts, the first FEMNCO Insights newsletter and festive greetings. Posts from Hardik's profile reached far more people than the FEMNCO page's own posts. Personal posts and posts opening with one big number did best, and sharing in steel groups added a second audience.",
 kpis=[('Hardik Joshi followers', '3,906', 'Baseline (13 Dec)'), ('FEMNCO page followers', '1,582', 'Baseline (13 Dec)'),
       ('Best post', '1,047', 'Impressions · METEC personal post'), ('FEMNCO page, 30 days', '211', 'Impressions · 5 reactions · 0 comments')],
 rows=[('Nov', 'METEC (personal post)', 'Hardik', 'Personal', 1047, 30, 2, 'best'),
       ('17 Nov', 'Company introduction', 'Hardik + 1 group', 'Company', 379, None, None, 'best', '256 on feed + 123 in a group'),
       ('24 Nov', "164.9 Mt: India's steel output", 'Hardik', 'Big number', 323, 4, None, 'best'),
       ('Nov', 'Birthday post', 'Hardik', 'Personal', 288, None, None, ''),
       ('25 Nov', 'Newsletter launch: FEMNCO Insights', 'Hardik', 'Newsletter', 286, 9, None, ''),
       ('26 Nov', 'A project is finished when the crew can run it', 'Hardik', 'Project story', 270, 7, 2, ''),
       ('12 Nov', 'Shutdowns are won before they start', 'Hardik', 'Advice list', 166, 6, None, ''),
       ('10 Nov', "India's demand running ahead of output", 'Hardik', 'Industry data', 161, 4, None, ''),
       ('19 Nov', 'Carousel: five questions before a revamp', 'FEMNCO page', 'Carousel', 73, 1, None, 'worst'),
       ('Nov', 'Dhanteras', 'Hardik + page', 'Festive', 206, None, None, '', '106 Hardik + 100 page'),
       ('Nov', 'Gujarati New Year', 'FEMNCO page', 'Festive', 206, None, None, ''),
       ('Nov', 'Diwali', 'Hardik + page', 'Festive', 121, None, None, '', '88 Hardik + 33 page')],
 worked=["Personal posts: the METEC post reached 1,047 people with 30 reactions, more than any company post.",
         "Opening with one big number: '164.9 million tonnes' reached 323 people, the best of the planned posts.",
         "Sharing in steel groups: the company introduction got 123 extra impressions from a single group.",
         "Posting from Hardik's profile: his posts reached 160 to 380 people each, against 73 for the page's carousel."],
 didnt=["The FEMNCO page on its own: 211 impressions and 5 reactions in 30 days, and no comments.",
        "List-style advice posts reached fewer people than number-led posts.",
        "Very few comments overall, so LinkedIn showed posts to fewer people after the first hour.",
        "Two posts (10 and 24 Nov) went out with a planning line left in the text."],
 changes=["Every post now goes out from Hardik's profile; the FEMNCO page reshares it.",
          "Each post is shared in 4 to 5 steel industry groups right after posting.",
          "Openings lead with one number or one strong line; fewer numbered lists.",
          "One or two first-person posts a month (January: 'Temporary' and the Budget post).",
          "Hardik replies to every comment in the first hour; every post ends with a simple question.",
          "Captions in the studio contain only the text to post, so nothing extra gets copied."],
 next="December report: follower growth from this baseline, the best and weakest December posts, and what changes in February.",
)

f = lambda n: '–' if n is None else f"{n:,}"
X = """.kp{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:14px 0}.kp div{border:1px solid #E3E5EE;border-radius:8px;padding:10px 12px}
.kp b{display:block;font-size:20pt;color:%s;line-height:1.1}.kp small{color:#5F6680;font-size:8.5pt}.kp i{display:block;font-style:normal;font-size:8pt;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:#5F6680;margin-bottom:4px}
td.r{text-align:right;font-weight:600;color:%s}tr.best td:first-child{box-shadow:inset 4px 0 0 #1F7A4D}tr.worst td:first-child{box-shadow:inset 4px 0 0 %s}
.c3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:14px}.c3 div{border:1px solid #E3E5EE;border-radius:8px;padding:10px 12px}.c3 h3{font-family:'Lora',serif;color:%s;margin:0 0 6px;font-size:12pt}.c3 ul{padding-left:16px;margin:0;font-size:9.3pt}.c3 li{margin-bottom:5px}""" % (NAVY, NAVY, RED, NAVY)
rows = ''.join(f"<tr class='{r[7]}'><td style='white-space:nowrap'>{e(r[0])}</td><td>{e(r[1])}{f'<br><small style=color:#5F6680>{e(r[8])}</small>' if len(r) > 8 else ''}</td><td>{e(r[2])}</td><td>{e(r[3])}</td><td class='r'>{f(r[4])}</td><td class='r'>{f(r[5])}</td><td class='r'>{f(r[6])}</td></tr>" for r in R['rows'])
body = f"""<div class='hd'><div><img src='{LOGO}' style='width:44mm'></div><div class='when'>LinkedIn performance report<span>Measured {e(R['measured'])}</span></div></div>
<div class='kick'>FEMNCO · Hardik Joshi's profile and the FEMNCO page</div><h1>{e(R['month'])}</h1><p class='sub' style='font-size:10.5pt'>{e(R['summary'])}</p>
<div class='kp'>{''.join(f'<div><i>{a}</i><b>{b}</b><small>{c}</small></div>' for a, b, c in R['kpis'])}</div>
<table class='ov' style='font-size:9.3pt'><tr><th>Date</th><th>Post</th><th>Where</th><th>Type</th><th style='text-align:right'>Impr.</th><th style='text-align:right'>React.</th><th style='text-align:right'>Comm.</th></tr>{rows}</table>
<p style='font-size:8.5pt;color:#5F6680;margin:6px 0 0'>Green edge: best performers · Red edge: weakest · – means not recorded. Follower counts are the starting point for measuring growth from December.</p>
<div class='c3'><div><h3>What worked</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in R['worked'])}</ul></div><div><h3>What didn't</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in R['didnt'])}</ul></div><div><h3>What we're changing</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in R['changes'])}</ul></div></div>
<div class='note'>Next: {e(R['next'])}</div>"""
out = pathlib.Path('/home/claude') / R['out']
with sync_playwright() as pw:
    br = pw.chromium.launch(); pg = br.new_page()
    t = B / 'tmp_r.html'; t.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{FONTCSS}{CSS}{X}</style></head><body>{body}</body></html>")
    pg.goto(t.resolve().as_uri(), wait_until='networkidle')
    foot = "<div style='font-size:7.5pt;color:#5F6680;width:100%;padding:0 15mm;display:flex;justify-content:space-between;font-family:DejaVu Sans'><span>FEMNCO · LinkedIn performance report · Prepared by Exposit Immersive Solutions</span><span>Page <span class='pageNumber'></span> of <span class='totalPages'></span></span></div>"
    pg.pdf(path=str(out), format='A4', print_background=True, display_header_footer=True, header_template='<span></span>', footer_template=foot, margin={'top': '14mm', 'bottom': '16mm', 'left': '14mm', 'right': '14mm'})
    t.unlink(); br.close()
print(out)
