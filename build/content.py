import json, pathlib
ROOT = pathlib.Path(__file__).parent.parent
HJ = "From Hardik's profile"
TAGS_SHARE = "After posting, share it in 4–5 steel industry groups and ask the FEMNCO page to reshare."

def js(var, key, obj, head):
    return f"{head}\n{var} = {var} || {{}};\n{var}[{json.dumps(key)}] = {json.dumps(obj, ensure_ascii=False, indent=2)};\n"

# ======================= DECEMBER 2026 =======================
dec = {
 "id": "2026-12", "label": "December 2026", "theme": "Closing the year",
 "note": "Posts 1 to 3 (1, 3 and 10 Dec) are already live; see Performance for how they did. Below are the remaining posts, rewritten for your profile after this month's review: short, number-led openings, one clear point, and a question at the end. Everything now goes out from your profile, and the FEMNCO page reshares it.",
 "posts": [
  {"id": "dec-15", "date": "2026-12-15", "time": "10:30 am IST", "where": HJ, "pillar": "Industry news", "format": "Image post",
   "title": "720,000 tonnes a year: design for maintenance from day one",
   "images": ["assets/2026-12/posts/dec-15-oman-eaf.png"], "checks": [],
   "caption": "720,000 tonnes a year. A 120-tonne electric arc furnace. A $291 million plan for Suhar, Oman.\n\nAtlas Steel has announced a new melt shop and a 700,000-tonne rebar mill in Suhar Industrial City. Good news for the Gulf's construction market.\n\nWhen I read about a new plant, I think about year five, not day one.\n\nThe decisions that make a plant easy or hard to maintain for the next 20 years are taken on the drawing board: whether every critical part can be reached and lifted out, whether the plant runs on a few standard spares or fifty variants, and whether there is room to grow at the next revamp.\n\nThey cost little on paper. They cost a lot to add once the plant is running.\n\nWhat is one thing you wish had been designed into your plant from day one?\n\nSource: Oman Observer, 31 Oct 2026.\n#Oman #SteelIndustry #EAF #SteelPlant #FEMNCO"},
  {"id": "dec-17", "date": "2026-12-17", "time": "10:30 am IST", "where": HJ, "pillar": "Service spotlight", "format": "Carousel (PDF)",
   "title": "The spare you cannot buy",
   "images": [f"assets/2026-12/posts/dec-17-spares-{i}.png" for i in range(1, 8)],
   "pdf": "assets/2026-12/posts/FEMNCO_Dec_Spares_Carousel.pdf",
   "checks": ["On LinkedIn, choose 'Add a document', upload the PDF and give it the title: The spare you cannot buy."],
   "caption": "The spare you cannot buy is usually the one nobody listed as obsolete.\n\nMost running mills have drives, PLCs or gearboxes whose makers ended support years ago. It is rarely a problem, until the day one of them fails and there is no part to order.\n\nA simple obsolescence register, kept next to the critical spares list, turns that surprise into a plan. I've put the five steps in this carousel.\n\nDoes your plant keep a list of equipment that is out of OEM support?\n#Spares #Obsolescence #MRO #SteelPlant #SteelIndustry"},
  {"id": "dec-22", "date": "2026-12-22", "time": "10:30 am IST", "where": HJ, "pillar": "Industry news", "format": "Image post",
   "title": "106.2 million tonnes: compete on cost per tonne",
   "images": ["assets/2026-12/posts/dec-22-china-exports.png"], "checks": [],
   "caption": "106.2 million tonnes.\n\nThat is how much finished steel China exported from January to November 2026, according to customs data. Down only 1.4% on last year. And in November alone, exports rose 7.4% to 10.72 million tonnes.\n\nThat pressure on prices is not going away soon, whether your plant is in India, the Middle East or Africa.\n\nNo plant can control import prices. Every plant can control its own cost per tonne. The margin usually hides in the same four places: yield losses, power and fuel per tonne, unplanned stoppages, and maintenance that is reactive instead of planned.\n\nWhich of these does your plant measure every shift?\n\nSource: China customs data, via GMK Center (8 Dec 2026).\n#SteelIndustry #CostPerTonne #PlantOptimisation #SteelPlant #Manufacturing"},
  {"id": "dec-25", "date": "2026-12-25", "time": "10:00 am IST", "where": HJ, "pillar": "Festive", "format": "Image post",
   "title": "Merry Christmas",
   "images": ["assets/2026-12/posts/dec-25-christmas.png"], "checks": [],
   "caption": "Merry Christmas to everyone celebrating today.\n\nA special thought for the plant teams who keep furnaces, mills and utilities running through the holidays, so the rest of us can take a day off. Thank you.\n\nWishing you and your families a peaceful Christmas.\n#MerryChristmas #SteelIndustry #FEMNCO"},
  {"id": "dec-31", "date": "2026-12-31", "time": "10:00 am IST", "where": HJ, "pillar": "Personal", "format": "Image post",
   "title": "Thank you for 2026",
   "images": ["assets/2026-12/posts/dec-31-new-year.png"],
   "checks": ["Personal posts did best this month. If you can, add one real moment from your year after the first paragraph: a project, a site visit or an event like METEC."],
   "caption": "2026 was the year FEMNCO started talking more openly on LinkedIn, and I want to thank everyone who read, commented and shared along the way.\n\nA few things that stayed with me from this year's conversations:\n→ The best plants treat maintenance as a production decision, not a cost.\n→ The fastest new capacity is often hidden inside a running plant.\n→ Planning early beats firefighting late, every time.\n\nThank you to our clients, our partners and the FEMNCO teams on sites across India, Africa, Asia and the Middle East for your trust this year.\n\nHere's to a safe and productive 2027. What is one thing you want your plant to do better next year?\n#HappyNewYear #SteelIndustry #FEMNCO"}
 ],
 "newsletter": {
  "name": "FEMNCO Insights", "edition": "Edition 2", "date": "2026-12-16", "time": "11:00 am IST",
  "title": "Five decisions to make before 2027: a year-end checklist for steel plants",
  "cover": "assets/2026-12/newsletter/femnco-insights-dec-2026-cover.png",
  "coverWeb": "assets/2026-12/newsletter/femnco-insights-dec-2026-cover-web.jpg",
  "where": "Published from the FEMNCO page as the LinkedIn newsletter, sent by email, and posted as this month's blog on femnco.com, all on the same day.",
  "reshare": "December's FEMNCO Insights is out: five decisions every steel plant team should make before 2027.\n\nThe one I'd start with is the first: build next year's maintenance budget from this year's failure log, not from last year's number.\n\nWhich decision would you add to the list?",
  "body": "December is when plants close the year, set budgets and lock in the plan for the next twelve months. This year, the numbers make that planning more important than usual.\n\nIndia's finished steel consumption grew 7.6% to 113.4 million tonnes from April to November, while crude steel output grew 2.8%, according to provisional Joint Plant Committee data released by the Ministry of Steel. Finished steel imports rose 33.3% to 5.64 million tonnes, and India remained a net importer. At the same time, China exported 106.2 million tonnes of finished steel from January to November, keeping pressure on prices across Asia, the Middle East and Africa.\n\nDemand is there, but margins have to be earned in the plant. Here are five decisions worth making before the new year starts.\n\n1. Build the maintenance budget from the failure log\nStart with this year's breakdowns, not last year's budget. Which failures cost the most downtime? Which spares were rushed in at premium prices? Which jobs were repeated? Put the money where the failures are, and move spending from emergency buying to planned work.\n\n2. Fix the critical spares list, and add an obsolescence register\nReview the critical spares list against real lead times. Then list the drives, PLCs and gearboxes whose makers have ended support, and decide in advance for each one: a last-time buy, a qualified alternative, or a planned retrofit.\n\n3. Lock the 2027 shutdown calendar early\nA shutdown planned in January goes far better than one planned in the last month. Fix the dates, freeze the scope early, and confirm long-lead spares and skilled manpower well ahead of each window.\n\n4. Pick one bottleneck to remove\nMost running plants have one step that sets the pace for the whole line: a ladle cycle, a reheating furnace or a single mill stand. Measure where the line waits, choose the one constraint worth fixing in 2027, and plan the work around a shutdown.\n\n5. Plan skills and manpower for peak work\nShutdowns and revamps all need skilled people at the same time. Agree early which work your own team will do, and where you will need outside support, so the right people are booked before the season fills up.\n\nReady for 2027\nNone of these decisions needs a large budget. They need a few days of focused planning before the year begins.\n\nFEMNCO works with steel plants across India, Africa, Asia and the Middle East on exactly this: optimisation audits, engineering for upgrades, field execution, MRO support and critical spares. To talk about your 2027 plan, write to us at info@femnco.com.",
  "email": {"subject": "Five decisions to make before 2027", "preview": "A year-end checklist for steel plant teams."},
  "sources": [
   {"label": "Ministry of Steel data, via Swarajya (6 Dec 2026)", "url": "https://swarajyamag.com/economy/indias-steel-consumption-rises-76-per-cent-to-1134-million-tonnes-in-april-november-crude-steel-output-grows-28-per-cent"},
   {"label": "China customs data, via GMK Center (8 Dec 2026)", "url": "https://gmk.center/en/news/china-cut-steel-exports-by-1-4-y-y-in-january-november/"}]
 }
}

# ======================= JANUARY 2027 =======================
J = "assets/2027-01/posts/"
jan = {
 "id": "2027-01", "label": "January 2027", "theme": "Numbers that run a plant",
 "note": "Eight posts, all from your profile, on Tuesdays and Thursdays at 10:30 am IST (festive posts at 9:00 am), plus Edition 3 of FEMNCO Insights on Wednesday 20 January. The mix follows what worked in November and December: big-number openings, two first-person posts, one video, one carousel and two festive greetings.",
 "posts": [
  {"id": "jan-05", "date": "2027-01-05", "time": "10:30 am IST", "where": HJ, "pillar": "Industry data", "format": "Image post",
   "title": "Demand grew 7.6%. Production grew 2.8%.",
   "images": [J + "jan-05-demand-vs-output.png"],
   "checks": ["If the April to December figures are out by 5 January, Roshan will send an updated caption and image."],
   "caption": "Demand grew 7.6%. Production grew 2.8%.\n\nThat is India's steel story for April to November 2026, according to provisional Ministry of Steel data. Finished steel consumption reached 113.4 million tonnes. Crude steel output grew far slower, and imports of finished steel jumped 33.3% to 5.64 million tonnes.\n\nNew plants take years to build. So in 2027, many of the extra tonnes will have to come from plants that are already running: removing the one step that sets the pace of the line, cutting unplanned stops, and recovering yield.\n\nThat is where I think the real opportunity is this year.\n\nWhere will the fastest extra tonnes come from in your plant?\n\nSource: Ministry of Steel, provisional JPC data (released 5 Dec 2026).\n#IndianSteel #SteelIndustry #Debottlenecking #SteelPlant #Manufacturing"},
  {"id": "jan-07", "date": "2027-01-07", "time": "10:30 am IST", "where": HJ, "pillar": "Personal view", "format": "Image post",
   "title": "'Temporary' is the most expensive word in a steel plant",
   "images": [J + "jan-07-temporary.png"],
   "checks": ["This is written as your own view. Change any line that doesn't sound like you, or add a real example from a site (without naming the plant)."],
   "caption": "\"Temporary\" might be the most expensive word in a steel plant.\n\nA temporary clamp. A temporary bypass. A spare borrowed from another line. Each one made sense on the day, because production had to restart.\n\nThe trouble starts when nobody owns it afterwards. Six months later it is part of the plant, nobody remembers why, and it becomes the cause of the next breakdown.\n\nThe plants that handle this well keep it simple. Every temporary fix gets an owner, an expiry date, and a slot in the next shutdown to be made permanent.\n\nHow many \"temporary\" fixes are running in your plant right now?\n#PlantMaintenance #Reliability #SteelPlant #MRO #SteelIndustry"},
  {"id": "jan-12", "date": "2027-01-12", "time": "10:30 am IST", "where": HJ, "pillar": "Service spotlight", "format": "Video (60 s)",
   "title": "Where does a rolling mill lose its tonnes?",
   "images": [J + "jan-12-yield-video.png"],
   "checks": ["Roshan's team will make the video from this script and send it to you for approval by 8 January. The image is the video's cover."],
   "script": [
    ["0–8s", "A rolling mill at full speed, hot bar running", "Every tonne of billet that doesn't become product was paid for twice."],
    ["8–18s", "Reheating furnace exit and descaler", "Some is lost as scale in the furnace."],
    ["18–28s", "Shear cutting crop ends", "Some at the shear, as crop ends cut longer than they need to be."],
    ["28–38s", "A cobble at a stand, crew clearing it", "Some in cobbles, which also stop the mill."],
    ["38–48s", "Bars on the cooling bed, size being checked", "And some as off-size bars that end up as seconds."],
    ["48–60s", "Engineers reviewing data; FEMNCO logo", "A FEMNCO yield audit measures each loss at its source and ranks the fixes by tonnes recovered. FEMNCO. Find the capacity you already own."]],
   "caption": "Every tonne of billet that doesn't become product was paid for twice: once to make it, and again to scrap or rework it.\n\nIn 60 seconds: the four places a rolling mill usually loses yield, and how a FEMNCO yield audit finds each one at its source.\n\nWhat is the yield gap between your best shift and your worst?\n#RollingMill #Yield #PlantOptimisation #SteelPlant #SteelIndustry"},
  {"id": "jan-14", "date": "2027-01-14", "time": "9:00 am IST", "where": HJ, "pillar": "Festive", "format": "Image post",
   "title": "Happy Uttarayan and Makar Sankranti",
   "images": [J + "jan-14-uttarayan.png"],
   "checks": ["Makar Sankranti falls on Friday 15 January in 2027. Post on the 14th or the 15th, whichever day the team celebrates."],
   "caption": "Happy Uttarayan and Makar Sankranti!\n\nMay the year ahead bring clear skies, strong strings, and plants that run as smoothly as a good kite on a steady wind.\n\nEnjoy the festival with your families, and stay safe on the terraces.\n#Uttarayan #MakarSankranti #HappyUttarayan #Ahmedabad #FEMNCO"},
  {"id": "jan-19", "date": "2027-01-19", "time": "10:30 am IST", "where": HJ, "pillar": "Plant optimisation", "format": "Carousel (PDF)",
   "title": "5 numbers every plant head should check every morning",
   "images": [J + f"jan-19-five-numbers-{i}.png" for i in range(1, 8)],
   "pdf": J + "FEMNCO_Jan_Five_Numbers_Carousel.pdf",
   "checks": ["On LinkedIn, choose 'Add a document', upload the PDF and give it the title: 5 numbers every plant head should check every morning."],
   "caption": "Five numbers tell you more about a steel plant than a 40-page monthly report.\n\nI've put them in this carousel: availability, yield, specific power, breakdown hours, and maintenance cost per tonne. None of them needs new software. They need to be measured the same way every day, and looked at every morning.\n\nWhich of the five does your plant track best? And which one gets ignored?\n#PlantOptimisation #SteelPlant #KPI #Manufacturing #SteelIndustry"},
  {"id": "jan-21", "date": "2027-01-21", "time": "10:30 am IST", "where": HJ, "pillar": "Industry data", "format": "Image post",
   "title": "115.7 kg per person: India's long runway",
   "images": [J + "jan-21-per-capita.png"], "checks": [],
   "caption": "115.7 kg.\n\nThat is how much finished steel India used per person in 2025-26, according to the Joint Plant Committee. The world average in 2025 was 209 kg, according to the World Steel Association.\n\nIndia's National Steel Policy aims for 158 kg per person and 300 million tonnes of capacity by 2030-31.\n\nThat gap is not a weakness. It is the runway. It also means the next five years will ask a lot of every plant, new and old: more tonnes, more uptime, and many more projects running at the same time.\n\nWhat do you think will be the biggest constraint: capital, skilled people, or execution capacity?\n\nSources: Ministry of Steel, Overview of the Steel Sector (July 2026); National Steel Policy 2017.\n#IndianSteel #SteelIndustry #Infrastructure #SteelPlant #Manufacturing"},
  {"id": "jan-26", "date": "2027-01-26", "time": "9:00 am IST", "where": HJ, "pillar": "Festive", "format": "Image post",
   "title": "Happy Republic Day",
   "images": [J + "jan-26-republic-day.png"], "checks": [],
   "caption": "Happy Republic Day.\n\nEvery bridge, rail line and building that goes up across the country starts in a steel plant somewhere. Proud to work alongside the teams who build, run and maintain them.\n\nJai Hind.\n#RepublicDay #India #IndianSteel #FEMNCO"},
  {"id": "jan-28", "date": "2027-01-28", "time": "10:30 am IST", "where": HJ, "pillar": "Industry view", "format": "Image post",
   "title": "Three things steel plant teams will watch in the Budget",
   "images": [J + "jan-28-budget.png"],
   "checks": ["Roshan will confirm the Budget date once it is announced. If it moves, this post moves with it."],
   "caption": "The Union Budget is days away. Here's what I'll be reading first, as someone who works with steel plants.\n\n1. Infrastructure spending. Roads, rail and housing are the biggest drivers of steel demand in India, and the capex number sets the tone for the year.\n2. Duties on key inputs. Coking coal, ferro alloys, scrap and imported equipment all feed straight into cost per tonne.\n3. Support for MSMEs and energy efficiency. Many secondary steel units are small businesses, and power is one of their biggest costs.\n\nWhatever the Budget brings, the plants that know their own numbers will respond fastest.\n\nWhat are you watching for in this year's Budget?\n#Budget2027 #UnionBudget #IndianSteel #SteelIndustry #Infrastructure"}
 ],
 "newsletter": {
  "name": "FEMNCO Insights", "edition": "Edition 3", "date": "2027-01-20", "time": "11:00 am IST",
  "title": "The five numbers that run a steel plant",
  "cover": "assets/2027-01/newsletter/femnco-insights-jan-2027-cover.png",
  "coverWeb": "assets/2027-01/newsletter/femnco-insights-jan-2027-cover-web.jpg",
  "where": "Published from the FEMNCO page as the LinkedIn newsletter, sent by email, and posted as this month's blog on femnco.com, all on the same day.",
  "reshare": "This month's FEMNCO Insights is about the five numbers we look at first in every plant audit.\n\nIf your plant could track only one of them every morning, which would it be?",
  "body": "Most plants are not short of data. They are short of the few numbers that everyone looks at, every morning, measured the same way.\n\nIndia's demand is growing faster than its output. Finished steel consumption rose 7.6% from April to November 2026, against 2.8% growth in crude steel production, according to provisional Ministry of Steel data. In that market, the plants that do best are the ones that get more good tonnes out of the equipment they already have. That starts with measuring the right things.\n\nHere are the five numbers we look at first in every FEMNCO plant optimisation audit.\n\n1. Availability\nHours the line was ready to run, divided by the hours it was planned to run. Track it daily, and watch the trend. A slow slide of one or two percent over a quarter usually means maintenance is falling behind.\n\n2. Yield\nGood tonnes out, divided by tonnes charged. Scale, crop ends, cobbles and off-size product all eat into it. Every percent of yield recovered is product you have already paid for.\n\n3. Specific power and fuel\nkWh and fuel per tonne. In EAF, induction furnace and reheating operations, energy is one of the largest cost lines, and it moves with practice, not just with prices. Measure it by shift, so the best shift becomes the standard.\n\n4. Breakdown hours, with causes\nUnplanned stops in hours, each with a cause. The hours tell you how much production you lost. The causes tell you what to fix. The top three causes should become next month's maintenance plan.\n\n5. Maintenance cost per tonne, planned versus emergency\nTotal spend matters less than the split. When emergency buying, rush freight and overtime make up a large share, money is leaking from reactive work.\n\nOne page, every morning\nNone of these needs new software. A one-page sheet, filled in the same way every day and reviewed in the morning meeting, is enough to start. After a month, the trends tell you where to focus. After a quarter, they tell you whether it worked.\n\nIf you would like a second pair of eyes on your plant's numbers, FEMNCO's plant optimisation audits start exactly here. Write to us at info@femnco.com.",
  "email": {"subject": "The five numbers that run a steel plant", "preview": "One page, every morning: what to measure first."},
  "sources": [{"label": "Ministry of Steel data, via Swarajya (6 Dec 2026)", "url": "https://swarajyamag.com/economy/indias-steel-consumption-rises-76-per-cent-to-1134-million-tonnes-in-april-november-crude-steel-output-grows-28-per-cent"}]
 }
}

ideas = [{
 "week": "14 – 20 December 2026", "published": "Friday, 11 December 2026",
 "ideas": [
  {"trend": "Evonith orders a 60-tonne Danieli Zero Power Furnace for its Wardha melt shop",
   "why": "A major Indian melt-shop order, announced on 7 December. The practical angle: installing a new furnace inside a plant that keeps running.",
   "source": {"label": "SteelOrbis, 7 Dec 2026", "url": "https://www.steelorbis.com/steel-news/latest-news/danieli-secures-zero-power-furnace-order-from-indias-evonith-value-steel-1496035.htm"},
   "replaces": "dec-15",
   "caption": "A new 60-tonne furnace for Wardha. The furnace is the easy part.\n\nEvonith Value Steel has ordered a Danieli Zero Power Furnace for its melt shop, designed for up to 85% hot metal and 36 to 40 heats a day.\n\nAt that pace, everything around the furnace has to keep up: cranes, ladles, hot metal handling and utilities. And in a running plant, every tie-in needs a shutdown window.\n\nThe projects that go smoothly map those tie-ins and windows early, so the new equipment goes in while production carries on.\n\nWhen your plant added new equipment, what was harder: the installation or the tie-ins?\n\nSource: SteelOrbis, 7 Dec 2026.\n#SteelIndustry #EAF #IndianSteel #ProjectEngineering #SteelPlant"},
  {"trend": "Emsteel, Itochu, JFE Steel and POSCO plan a joint venture to make HBI",
   "why": "More hot briquetted iron on the market matters to EAF and induction furnace plants in India, the Middle East and Africa. A new charge material changes how a furnace runs.",
   "source": {"label": "SteelOrbis, 7 Dec 2026", "url": "https://www.steelorbis.com/steel-news/latest-news/emsteel-itochu-jfe-steel-and-posco-to-establish-hbi-joint-venture-1496044.htm"},
   "replaces": "dec-22",
   "caption": "Emsteel, Itochu, JFE Steel and POSCO plan a joint venture to make HBI.\n\nMore hot briquetted iron on offer is good news for EAF and induction furnace plants across India, the Middle East and Africa. But a new charge material changes more than the purchase order. It changes melting practice, power use, slag and handling.\n\nBefore switching supply, a structured trial pays for itself: measure kWh per tonne, yield and refractory wear on the new mix against the old one.\n\nHas your plant changed its charge mix recently? What surprised you?\n\nSource: SteelOrbis, 7 Dec 2026.\n#HBI #EAF #SteelIndustry #SteelPlant"},
  {"trend": "Idle lines still need maintenance",
   "why": "Year-end slowdowns and planned outages leave equipment parked in many plants this month. A practical, evergreen point that invites comments.",
   "caption": "A stopped line does not stop wearing. It just wears differently.\n\nWhen a mill or furnace is parked for weeks, bearings pick up false brinelling, hydraulic oil varnishes, and cables and panels take in moisture. The real cost shows up on the day you restart.\n\nTreat preservation as a maintenance job: a checklist, periodic rotation, regular inspections and a written restart plan. Then the line comes back when the market does.\n\nIs any part of your plant parked right now? How are you preserving it?\n#PlantMaintenance #Reliability #SteelPlant #MRO"}]
}]

# ======================= PERFORMANCE REPORTS =======================
reports = [{
 "id": "2026-11", "label": "November 2026 (to 13 December)", "period": "First posts in November to 13 December 2026",
 "measured": "13 December 2026, from LinkedIn analytics on Hardik's profile and the FEMNCO page",
 "followers": [
  {"name": "Hardik's profile", "now": 3906, "change": None, "note": "Baseline. Growth is measured from here."},
  {"name": "FEMNCO page", "now": 1582, "change": None, "note": "Baseline. Growth is measured from here."}],
 "headline": "Posts from Hardik's profile reached far more people than the FEMNCO page's own posts, which reached 211 people in the whole month. Personal posts and posts that open with one big number did best. Sharing in steel groups added a second audience.",
 "posts": [
  {"date": "Nov", "title": "METEC (personal post)", "where": "Hardik", "type": "Personal", "impressions": 1047, "reactions": 30, "comments": 2, "best": True},
  {"date": "24 Nov", "title": "164.9 Mt: India's steel output", "where": "Hardik", "type": "Big number", "impressions": 323, "reactions": 4, "comments": None, "best": True},
  {"date": "10 Dec", "title": "Video: hidden capacity", "where": "Hardik + 5 groups", "type": "Video", "impressions": 338, "reactions": 9, "comments": None, "best": True, "note": "75 on feed + 263 in groups"},
  {"date": "Nov", "title": "Birthday post", "where": "Hardik", "type": "Personal", "impressions": 288, "reactions": None, "comments": None},
  {"date": "Nov", "title": "Newsletter launch", "where": "Hardik", "type": "Newsletter", "impressions": 286, "reactions": 9, "comments": None},
  {"date": "26 Nov", "title": "Project handover", "where": "Hardik", "type": "Project story", "impressions": 270, "reactions": 7, "comments": 2},
  {"date": "17 Nov", "title": "Company introduction", "where": "Hardik + 1 group", "type": "Company", "impressions": 379, "reactions": None, "comments": None, "note": "256 on feed + 123 in a group"},
  {"date": "1 Dec", "title": "92%: JSW utilisation", "where": "Hardik", "type": "Big number", "impressions": 197, "reactions": 3, "comments": None},
  {"date": "12 Nov", "title": "Shutdown planning", "where": "Hardik", "type": "Advice list", "impressions": 166, "reactions": 6, "comments": None},
  {"date": "10 Nov", "title": "India demand", "where": "Hardik", "type": "Industry data", "impressions": 161, "reactions": 4, "comments": None},
  {"date": "3 Dec", "title": "Budget from the failure log", "where": "Hardik", "type": "Advice list", "impressions": 65, "reactions": 1, "comments": None, "worst": True},
  {"date": "19 Nov", "title": "Revamp carousel", "where": "FEMNCO page", "type": "Carousel", "impressions": 73, "reactions": 1, "comments": None, "worst": True},
  {"date": "Nov", "title": "Dhanteras", "where": "Hardik + page", "type": "Festive", "impressions": 206, "reactions": None, "comments": None, "note": "106 Hardik + 100 page"},
  {"date": "Nov", "title": "Diwali", "where": "Hardik + page", "type": "Festive", "impressions": 121, "reactions": None, "comments": None, "note": "88 Hardik + 33 page"},
  {"date": "Nov", "title": "Gujarati New Year", "where": "FEMNCO page", "type": "Festive", "impressions": 206, "reactions": None, "comments": None}],
 "worked": [
  "Personal posts: the METEC post reached 1,047 people with 30 reactions, more than any company post.",
  "Opening with one big number (164.9 Mt, 92%) got more reach than advice-style openings.",
  "Sharing in steel groups: the video and the company introduction more than doubled their reach through groups.",
  "Posting from Hardik's profile: his posts reached far more people than the FEMNCO page's own posts."],
 "didnt": [
  "The FEMNCO page on its own: 211 impressions and 5 reactions in a month, and no comments.",
  "List-style advice posts (the budget post reached only 65 people).",
  "Very few comments overall, so LinkedIn showed posts to fewer people after the first hour.",
  "Two posts went out with a planning line (date and 'From Hardik Joshi's profile') left in the text."],
 "changes": [
  "Every post now goes out from Hardik's profile, and the FEMNCO page reshares it.",
  "Each post is shared in 4 to 5 steel industry groups right after posting.",
  "Openings lead with one number or one strong line; fewer numbered lists.",
  "One or two first-person posts every month (January: 'Temporary' and the Budget post).",
  "Hardik replies to every comment in the first hour, and ends each post with a simple question.",
  "Captions in the studio contain only the text to post, so nothing extra gets copied."],
 "next": "December report: on 31 December, with follower growth from this baseline, the best and weakest posts, and what changes in February."
}]

(ROOT / 'data/months/2026-12.js').write_text(js('window.STUDIO_MONTHS', '2026-12', dec, '// December 2026: remaining posts and FEMNCO Insights Edition 2.'))
(ROOT / 'data/months/2027-01.js').write_text(js('window.STUDIO_MONTHS', '2027-01', jan, '// January 2027: posts and FEMNCO Insights Edition 3.'))
(ROOT / 'data/manifest.js').write_text('// List of months shown in the studio, oldest first. Add each new month here.\nwindow.STUDIO_MANIFEST = ["2026-12", "2027-01"];\n')
(ROOT / 'data/weekly-ideas.js').write_text('// Weekly ideas. A new week is added at the TOP of this list every Friday.\nwindow.WEEKLY_IDEAS = ' + json.dumps(ideas, ensure_ascii=False, indent=2) + ';\n')
(ROOT / 'data/reports.js').write_text('// Monthly performance reports, newest first. A new report is added at the end of each month.\nwindow.STUDIO_REPORTS = ' + json.dumps(reports, ensure_ascii=False, indent=2) + ';\n')
print('ok')
