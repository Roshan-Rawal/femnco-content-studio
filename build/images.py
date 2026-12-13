import sys, pathlib, subprocess, shutil
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from render import *

ROOT = B.parent
D12 = ROOT / 'assets/2026-12'
J01 = ROOT / 'assets/2027-01'
WSVG = (B / 'femnco-white.svg').resolve().as_uri()
HJ = 'HARDIK JOSHI · FEMNCO ENGINEERING'
items = []

def post(path, pill, footer, inner, src=''):
    items.append((path, page(frame(pill, footer, inner, src)), 1254, 1254))

def two_cards(a, b, top=470):
    return f"""<div style='position:absolute;left:72px;right:72px;top:{top}px;display:grid;grid-template-columns:1fr 1fr;gap:34px'>
      <div class='card'><div class='big' style='color:{RED}'>{a[0]}</div><div class='lab'>{a[1]}</div><div class='note'>{a[2]}</div></div>
      <div class='card n'><div class='big'>{b[0]}</div><div class='lab'>{b[1]}</div><div class='note'>{b[2]}</div></div></div>"""

def head(h, sub='', top=278, size=62, width=1110):
    return f"<div style='position:absolute;left:72px;top:{top}px;width:{width}px'><h1 style='font-size:{size}px'>{h}</h1>{f'<div class=sub>{sub}</div>' if sub else ''}</div>"

def box(kick, tags, top):
    return f"<div class='box' style='position:absolute;left:72px;right:72px;top:{top}px'><div class='kick'>{kick}</div><div class='tags'>{''.join(f'<span>{t}</span>' for t in tags)}</div></div>"

# ---------------- December ----------------
post(D12/'posts/dec-22-china-exports.png', 'CHINA · JAN–NOV 2026', 'FEMNCO ENGINEERING · PLANT OPTIMISATION',
     head('Import pressure is here to stay.<br>Compete on cost per tonne.', "China's finished steel exports, January to November 2026")
     + two_cards(('106.2 Mt', 'STEEL EXPORTED', 'Down only 1.4% on last year'), ('10.72 Mt', 'IN NOVEMBER ALONE', 'Up 7.4% on November 2025'))
     + box('WHERE THE MARGIN IS', ['Yield', 'Power &amp; fuel', 'Uptime', 'Planned maintenance'], 800),
     'Source: China customs data, via GMK Center (8 Dec 2026)')

tree = ''.join(f"<div style='width:{w}px;height:30px;margin:0 auto 12px;background:linear-gradient(180deg,#C9D2F0,#8E9BC9);border-radius:4px;position:relative'>"
               + ''.join(f"<i style='position:absolute;top:8px;left:{x}px;width:14px;height:14px;border-radius:50%;background:{c};box-shadow:0 0 14px {c}'></i>" for x, c in dots)
               + "</div>" for w, dots in [(110, [(48, '#F4C25B')]), (180, [(30, RED), (130, '#F4C25B')]), (250, [(40, '#F4C25B'), (120, RED), (200, '#F4C25B')]),
                                          (320, [(30, RED), (110, '#F4C25B'), (190, RED), (270, '#F4C25B')]), (390, [(40, '#F4C25B'), (140, RED), (240, '#F4C25B'), (330, RED)])])
xmas_panel = f"""<div class='panel'><div style='padding:44px 40px 0;font-size:27px;font-weight:700'>Season's greetings</div>
  <div style='margin-top:70px;text-align:center'><div style='font-size:70px;color:#F4C25B;line-height:1;margin-bottom:16px'>&#9733;</div>{tree}
  <div style='width:56px;height:70px;margin:0 auto;background:#5A6287;border-radius:0 0 6px 6px'></div>
  <div style='width:440px;height:6px;margin:0 auto;background:#fff;border-radius:3px'></div></div>
  <div style='position:absolute;left:40px;bottom:46px;font-size:20px;font-weight:700;letter-spacing:3px;color:#B9C0DD'>FROM ALL OF US AT FEMNCO</div></div>"""
post(D12/'posts/dec-25-christmas.png', 'MERRY CHRISTMAS', HJ,
     head('Merry<br>Christmas.', '', 300, 78, 560)
     + f"<div style='position:absolute;left:72px;top:520px;width:150px;height:12px;background:{RED};border-radius:6px'></div>"
     + "<div class='box' style='position:absolute;left:72px;top:590px;width:556px'><div style='font-size:29px;font-weight:700;line-height:1.4'>To the plant teams keeping the furnaces running through the holidays: thank you.</div></div>"
     + "<div style='position:absolute;left:72px;top:900px;width:540px;font-size:24px;color:#5A6287;line-height:1.5'>Wishing you and your families a peaceful Christmas.</div>"
     + xmas_panel)

ny_panel = f"""<div class='panel'><div style='padding:44px 40px 0;font-size:27px;font-weight:700'>Thank you for 2026</div>
  <div style='position:absolute;left:0;right:0;top:330px;height:300px;overflow:hidden'>
    <div style='position:absolute;left:82px;top:40px;width:400px;height:400px;border-radius:50%;background:radial-gradient(circle,#F4C25B 0%,{RED} 55%,rgba(232,32,74,0) 72%);opacity:.95'></div></div>
  <div style='position:absolute;left:0;right:0;top:600px;height:6px;background:#fff'></div>
  <div style='position:absolute;left:0;right:0;top:250px;text-align:center;font-size:150px;font-weight:700;letter-spacing:4px'>2027</div>
  <div style='position:absolute;left:40px;bottom:46px;font-size:20px;font-weight:700;letter-spacing:3px;color:#B9C0DD'>SAFE · PRODUCTIVE · ON SCHEDULE</div></div>"""
post(D12/'posts/dec-31-new-year.png', 'HAPPY NEW YEAR', HJ,
     head('Thank you<br>for 2026.', '', 300, 78, 560)
     + f"<div style='position:absolute;left:72px;top:520px;width:150px;height:12px;background:{RED};border-radius:6px'></div>"
     + "<div class='box' style='position:absolute;left:72px;top:590px;width:556px'><div class='kick'>WISHING EVERY PLANT IN 2027</div><div style='font-size:29px;font-weight:700;line-height:1.75;margin-top:14px'>Safe shutdowns<br>Fewer breakdowns<br>More good tonnes</div></div>"
     + ny_panel)

COVER_CSS = f"""body{{background:linear-gradient(110deg,#151C4B 0%,#1F2A5C 55%,#26357A 100%);color:#fff}}
body:after{{content:'';position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:60px 60px}}
body>*{{position:relative;z-index:1}}
.cl{{position:absolute;left:110px;top:100px;width:470px}}
.k{{position:absolute;left:110px;top:300px;font-size:30px;font-weight:700;letter-spacing:7px;color:#F06A86}}
.t{{position:absolute;left:110px;top:360px;width:880px;font-size:92px;font-weight:700;line-height:1.08}}
.r{{position:absolute;left:110px;width:180px;height:14px;border-radius:7px;background:{RED}}}
.chips{{position:absolute;left:110px;top:940px;display:flex;gap:18px}}
.chips span{{border:2px solid rgba(255,255,255,.55);border-radius:40px;padding:12px 26px;font-size:26px}}
.list{{position:absolute;right:110px;top:210px;width:640px;display:flex;flex-direction:column;gap:22px}}
.li{{background:rgba(255,255,255,.07);border:2px solid rgba(255,255,255,.14);border-radius:20px;padding:26px 30px;display:flex;gap:26px;align-items:center;font-size:31px;font-weight:700}}
.li b{{color:{RED};font-size:44px;width:70px}}"""

def cover(path, edition, month, title, tline, entries):
    html = page(f"""<img class='cl' src='{WSVG}'><div class='k'>FEMNCO INSIGHTS</div><div class='t'>{title}</div>
      <div class='r' style='top:{tline}px'></div>
      <div class='chips'><span><b>{edition}</b></span><span>{month}</span></div>
      <div class='list'>{''.join(f"<div class='li'><b>{i+1:02d}</b>{e}</div>" for i, e in enumerate(entries))}</div>""", 1920, 1080, COVER_CSS)
    items.append((path, html, 1920, 1080))

cover(D12/'newsletter/femnco-insights-dec-2026-cover.png', 'Edition 2', 'December 2026', 'Five decisions to make before 2027', 760,
      ['Budget from the failure log', 'Critical spares + obsolescence', 'Lock the shutdown calendar', 'Remove one bottleneck', 'Plan skills for peak work'])

# ---------------- January ----------------
post(J01/'posts/jan-05-demand-vs-output.png', 'INDIA · APR–NOV 2026', 'FEMNCO ENGINEERING · PLANT OPTIMISATION',
     head('Demand is growing faster<br>than production.', "India's steel, April to November 2026")
     + two_cards(('+7.6%', 'CONSUMPTION', '113.4 Mt of finished steel'), ('+2.8%', 'CRUDE STEEL OUTPUT', '113.5 Mt produced'))
     + box('FINISHED STEEL IMPORTS', ['5.64 Mt', 'Up 33.3%', 'India still a net importer'], 800),
     'Source: Ministry of Steel, provisional JPC data (5 Dec 2026)')

post(J01/'posts/jan-07-temporary.png', 'FROM THE SITE', HJ,
     f"<div style='position:absolute;left:66px;top:250px;font-size:220px;font-weight:700;color:{RED};line-height:1'>&ldquo;</div>"
     + head('&lsquo;Temporary&rsquo; is the most expensive word in a steel plant.', '', 440, 74, 1100)
     + box('EVERY TEMPORARY FIX NEEDS', ['An owner', 'An expiry date', 'A slot in the next shutdown'], 800))

yl = ''.join(f"<div style='position:absolute;left:{x}px;top:{y}px;text-align:center;width:120px'><div style='width:26px;height:26px;border-radius:50%;background:{RED};margin:0 auto 10px;box-shadow:0 0 0 8px rgba(232,32,74,.25)'></div><div style='font-size:19px;font-weight:700'>{t}</div></div>"
             for x, y, t in [(20, 476, 'Scale'), (150, 476, 'Crop ends'), (280, 476, 'Cobbles'), (410, 476, 'Off-size')])
video_panel = f"""<div class='panel'><div style='padding:44px 40px 0;font-size:27px;font-weight:700'>Rolling mill yield</div>
  <div style='position:absolute;left:207px;top:150px;width:150px;height:150px;border-radius:50%;background:{RED};display:flex;align-items:center;justify-content:center'>
    <div style='width:0;height:0;border-top:34px solid transparent;border-bottom:34px solid transparent;border-left:56px solid #fff;margin-left:12px'></div></div>
  <div style='position:absolute;left:40px;right:40px;top:420px;height:14px;border-radius:7px;background:linear-gradient(90deg,#F4C25B,{RED})'></div>{yl}
  <div style='position:absolute;left:40px;bottom:46px;font-size:20px;font-weight:700;letter-spacing:3px;color:#B9C0DD'>60-SECOND VIDEO</div></div>"""
post(J01/'posts/jan-12-yield-video.png', 'VIDEO · 60 SECONDS', 'FEMNCO ENGINEERING · PLANT OPTIMISATION',
     head('Where does a rolling mill lose its tonnes?', '', 300, 64, 560)
     + f"<div style='position:absolute;left:72px;top:620px;width:150px;height:12px;background:{RED};border-radius:6px'></div>"
     + "<div class='box' style='position:absolute;left:72px;top:690px;width:556px'><div style='font-size:28px;font-weight:700;line-height:1.45'>Every tonne that doesn't become product was paid for twice.</div></div>"
     + video_panel)

def kite(x, y, s, c1, c2, rot):
    return (f"<div style='position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({rot}deg);background:linear-gradient(135deg,{c1} 50%,{c2} 50%);border-radius:6px'></div>")
kites = f"""<div class='panel'><div style='padding:44px 40px 0;font-size:27px;font-weight:700'>Uttarayan 2027</div>
  {kite(250, 170, 170, RED, '#F4C25B', 45)}{kite(90, 360, 110, '#fff', RED, 38)}{kite(360, 430, 90, '#F4C25B', '#fff', 52)}
  <svg style='position:absolute;left:0;top:0' width='564' height='788'><path d='M335 345 C 300 500, 220 580, 90 690' stroke='#fff' stroke-width='3' fill='none' opacity='.8'/>
  <path d='M145 470 C 160 560, 130 630, 80 690' stroke='#fff' stroke-width='2' fill='none' opacity='.6'/><path d='M405 520 C 420 600, 390 650, 330 690' stroke='#fff' stroke-width='2' fill='none' opacity='.6'/></svg>
  <div style='position:absolute;left:40px;bottom:46px;font-size:20px;font-weight:700;letter-spacing:3px;color:#B9C0DD'>FLY HIGH · STAY SAFE</div></div>"""
post(J01/'posts/jan-14-uttarayan.png', 'HAPPY UTTARAYAN', HJ,
     head('Happy Uttarayan<br>and Makar<br>Sankranti.', '', 300, 70, 560)
     + f"<div style='position:absolute;left:72px;top:640px;width:150px;height:12px;background:{RED};border-radius:6px'></div>"
     + "<div class='box' style='position:absolute;left:72px;top:710px;width:556px'><div style='font-size:29px;font-weight:700;line-height:1.45'>May 2027 bring clear skies, strong strings and smooth-running plants.</div></div>"
     + kites)

post(J01/'posts/jan-21-per-capita.png', 'INDIA · PER CAPITA STEEL', 'FEMNCO ENGINEERING · PROJECT STRATEGY &amp; ENGINEERING',
     head("India's steel story has<br>a long runway.", 'Finished steel used per person, per year')
     + two_cards(('115.7 kg', 'INDIA, 2025–26', 'Joint Plant Committee'), ('209 kg', 'WORLD AVERAGE, 2025', 'World Steel Association'))
     + box('NATIONAL STEEL POLICY TARGETS FOR 2030–31', ['158 kg per person', '300 Mt capacity'], 800),
     'Sources: Ministry of Steel, Overview of the Steel Sector (Jul 2026); National Steel Policy 2017')

rd_panel = f"""<div class='panel'><div style='padding:44px 40px 0;font-size:27px;font-weight:700'>26 January 2027</div>
  <div style='position:absolute;left:-40px;right:-40px;top:250px;height:90px;background:#FF9933;transform:rotate(-6deg);border-radius:46px'></div>
  <div style='position:absolute;left:-40px;right:-40px;top:370px;height:90px;background:#fff;transform:rotate(-6deg);border-radius:46px'></div>
  <div style='position:absolute;left:-40px;right:-40px;top:490px;height:90px;background:#138808;transform:rotate(-6deg);border-radius:46px'></div>
  <div style='position:absolute;left:40px;bottom:46px;font-size:20px;font-weight:700;letter-spacing:3px;color:#B9C0DD'>JAI HIND</div></div>"""
post(J01/'posts/jan-26-republic-day.png', 'REPUBLIC DAY', HJ,
     head('Happy<br>Republic<br>Day.', '', 300, 78, 560)
     + f"<div style='position:absolute;left:72px;top:610px;width:150px;height:12px;background:{RED};border-radius:6px'></div>"
     + "<div class='box' style='position:absolute;left:72px;top:680px;width:556px'><div style='font-size:29px;font-weight:700;line-height:1.45'>Every bridge, rail line and building starts in a steel plant somewhere.</div></div>"
     + rd_panel)

budget_list = ''.join(f"""<div class='card{'' if i == 0 else ' n'}' style='padding:26px 30px 26px 48px;display:flex;gap:28px;align-items:center'>
   <div style='font-size:60px;font-weight:700;color:{RED if i == 0 else NAVY};width:80px'>{i+1:02d}</div>
   <div><div style='font-size:31px;font-weight:700'>{t}</div><div class='note' style='margin-top:6px'>{n}</div></div></div>"""
   for i, (t, n) in enumerate([('Infrastructure spending', 'Roads, rail and housing drive steel demand'),
                               ('Duties on key inputs', 'Coking coal, ferro alloys, scrap, equipment'),
                               ('MSME and energy support', 'Power is a top cost for secondary steel')]))
post(J01/'posts/jan-28-budget.png', 'UNION BUDGET 2027–28', 'FEMNCO ENGINEERING · STEEL INDUSTRY',
     head('Three things steel plant teams<br>will watch in the Budget.', '', 278, 56)
     + f"<div style='position:absolute;left:72px;right:72px;top:470px;display:flex;flex-direction:column;gap:30px'>{budget_list}</div>"
     + f"<div style='position:absolute;left:72px;right:72px;top:960px;font-size:27px;font-weight:700;color:{RED}'>Plants that know their own numbers respond fastest.</div>")

# carousel: 5 numbers
SL = [('01', 'Availability', 'Hours the line was ready to run, divided by the hours it was planned to run.', 'A slow slide of 1–2% over a quarter usually means maintenance is falling behind.'),
      ('02', 'Yield', 'Good tonnes out, divided by tonnes charged.', 'Every 1% of yield recovered is product you have already paid for.'),
      ('03', 'Specific power', 'kWh and fuel per tonne, measured by shift.', 'It moves with practice, not just prices. Make the best shift the standard.'),
      ('04', 'Breakdown hours', 'Unplanned stops in hours, each with a cause.', "The top three causes are next month's maintenance plan."),
      ('05', 'Maintenance cost per tonne', 'Total spend, split into planned and emergency work.', 'A high emergency share means money is leaking from reactive work.')]
car = []
p = J01/'posts/jan-19-five-numbers-1.png'; car.append(p)
post(p, '5 NUMBERS · 1/7', 'FEMNCO ENGINEERING · PLANT OPTIMISATION',
     head('5 numbers every plant head should check every morning.', '', 330, 80, 1100)
     + box('ONE PAGE · EVERY MORNING', ['Availability', 'Yield', 'Specific power', 'Breakdown hours', 'Cost per tonne'], 760)
     + f"<div style='position:absolute;right:72px;top:1030px;font-size:24px;font-weight:700;color:{RED}'>Swipe &rarr;</div>")
for i, (n, t, d, w) in enumerate(SL):
    p = J01/f'posts/jan-19-five-numbers-{i+2}.png'; car.append(p)
    post(p, f'5 NUMBERS · {i+2}/7', 'FEMNCO ENGINEERING · PLANT OPTIMISATION',
         f"<div style='position:absolute;left:72px;top:290px;font-size:170px;font-weight:700;color:{RED};line-height:1'>{n}</div>"
         + head(t, '', 490, 72 if len(t) < 20 else 62, 1100)
         + f"<div style='position:absolute;left:72px;top:{600 if len(t) < 20 else 600}px;width:1100px;font-size:34px;line-height:1.45;color:#3A4270'>{d}</div>"
         + f"<div class='box' style='position:absolute;left:72px;right:72px;top:790px'><div class='kick'>WHY IT MATTERS</div><div style='font-size:31px;font-weight:700;line-height:1.4;margin-top:14px'>{w}</div></div>")
p = J01/'posts/jan-19-five-numbers-7.png'; car.append(p)
post(p, '5 NUMBERS · 7/7', 'FEMNCO ENGINEERING · PLANT OPTIMISATION',
     head('Five numbers.<br>One page.<br>Every morning.', '', 320, 84, 1100)
     + f"<div style='position:absolute;left:72px;top:660px;width:150px;height:12px;background:{RED};border-radius:6px'></div>"
     + "<div class='box' style='position:absolute;left:72px;right:72px;top:730px'><div style='font-size:31px;font-weight:700;line-height:1.45'>Which one does your plant track best? Tell me in the comments.</div><div class='note' style='margin-top:12px'>FEMNCO plant optimisation audits start here · femnco.com</div></div>")

cover(J01/'newsletter/femnco-insights-jan-2027-cover.png', 'Edition 3', 'January 2027', 'The five numbers that run a steel plant', 760,
      ['Availability', 'Yield', 'Specific power &amp; fuel', 'Breakdown hours', 'Maintenance cost per tonne'])

if __name__ == '__main__':
    only = sys.argv[1:]
    sel = [i for i in items if not only or any(o in str(i[0]) for o in only)]
    shoot(sel)
    for path, *_ in sel:
        web(path)
    if not only or any('five' in o for o in only):
        to_pdf(car, J01/'posts/FEMNCO_Jan_Five_Numbers_Carousel.pdf')

def video_cover(path, pill, footer, title, line, panel_title, dots, tsize=64):
    yl2 = ''.join(f"<div style='position:absolute;left:{20+k*130}px;top:476px;text-align:center;width:120px'><div style='width:26px;height:26px;border-radius:50%;background:{RED};margin:0 auto 10px;box-shadow:0 0 0 8px rgba(232,32,74,.25)'></div><div style='font-size:19px;font-weight:700'>{t}</div></div>" for k, t in enumerate(dots))
    panel = f"""<div class='panel'><div style='padding:44px 40px 0;font-size:27px;font-weight:700'>{panel_title}</div>
      <div style='position:absolute;left:207px;top:150px;width:150px;height:150px;border-radius:50%;background:{RED};display:flex;align-items:center;justify-content:center'>
        <div style='width:0;height:0;border-top:34px solid transparent;border-bottom:34px solid transparent;border-left:56px solid #fff;margin-left:12px'></div></div>
      <div style='position:absolute;left:40px;right:40px;top:420px;height:14px;border-radius:7px;background:linear-gradient(90deg,#F4C25B,{RED})'></div>{yl2}
      <div style='position:absolute;left:40px;bottom:46px;font-size:20px;font-weight:700;letter-spacing:3px;color:#B9C0DD'>{pill}</div></div>"""
    post(path, pill, footer, head(title, '', 300, tsize, 560)
         + f"<div style='position:absolute;left:72px;top:640px;width:150px;height:12px;background:{RED};border-radius:6px'></div>"
         + f"<div class='box' style='position:absolute;left:72px;top:710px;width:556px'><div style='font-size:28px;font-weight:700;line-height:1.45'>{line}</div></div>" + panel)

N11 = ROOT / 'assets/2026-11'
video_cover(N11/'posts/nov-17-company-video.png', 'VIDEO · 75 SECONDS', 'FEMNCO ENGINEERING PVT. LTD.', 'One partner, for the life of your plant.',
            'Optimise, upgrade and keep steel plants running, for over 18 years.', 'Who we are', ['Optimise', 'Engineer', 'Execute', 'Support'])
video_cover(D12/'posts/dec-10-hidden-capacity-video.png', 'VIDEO · 60 SECONDS', 'FEMNCO ENGINEERING · PLANT OPTIMISATION', 'Find the capacity you already own.',
            'Every running plant has one step that sets the pace for the whole line.', 'Hidden capacity', ['Measure', 'Find', 'Plan', 'Fix'])
