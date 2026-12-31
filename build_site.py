#!/usr/bin/env python3
"""TaskNest Digital Service — multi-page static site generator.
Run: python3 build_site.py  (regenerates all .html pages, sitemap.xml, robots.txt)
Edit SERVICES / CONFIG below, then re-run and push to GitHub.
"""
import html, os

CONFIG = dict(name="TaskNest Digital Service", short="TaskNest",
              whatsapp="919776986830", wa_display="+91 9776986830",
              email="support@tasknest.me", domain="https://www.tasknest.me")

# slug, title, category, icon, short desc, price, documents, time
SERVICES = [
("pan-card","PAN Card","Documents","🪪","Naya PAN card, naam/photo correction, reprint aur khoya PAN dobara mangwana.","₹149 se","Aadhaar card, passport photo, signature","7–15 din (NSDL/UTI par nirbhar)"),
("voter-id","Voter ID Card","Documents","🗳️","Naya voter card, correction, address change aur EPIC card download.","₹99 se","Aadhaar, photo, address proof","BLO verification ke baad"),
("ayushman-card","Ayushman Card","Health","🏥","Ayushman Bharat card banana, eligibility check aur correction me sahayata.","₹99 se","Aadhaar, ration card / parivar ID","Eligibility par nirbhar"),
("abha-card","ABHA Health ID","Health","❤️","ABHA health ID banana aur existing ABHA se judi sahayata.","₹79 se","Aadhaar / mobile number","Turant (online)"),
("ration-card","Ration Card","Documents","🍚","Naya ration card, naam jodna-ghatana, correction aur status check.","₹149 se","Aadhaar, parivar ke sabhi sadasyon ke documents","Rajya ke niyam par nirbhar"),
("jati-niwas-aay","Jati / Niwas / Aay Praman Patra","Certificates","📜","Bihar RTPS sahit rajya ke jati, niwas aur aay praman patra ka online aavedan.","₹99 se","Aadhaar, photo, purana praman patra (yadi ho)","7–21 din (vibhag par nirbhar)"),
("ews-obc-certificate","EWS / OBC-NCL Certificate","Certificates","📄","EWS aur OBC Non-Creamy Layer praman patra ke liye aavedan sahayata.","₹149 se","Aadhaar, aay praman, jati praman","Vibhag par nirbhar"),
("janm-praman-patra","Janm Praman Patra","Certificates","👶","Birth certificate aavedan, correction aur download sahayata.","₹149 se","Hospital record / Aadhaar, mata-pita ke documents","Nagar nikay par nirbhar"),
("aadhaar-seva","Aadhaar Seva Sahayata","Documents","🔐","Aadhaar download, PVC card order, status check aur appointment ki jankari.","₹79 se","Aadhaar number (OTP kabhi share na karein)","Seva par nirbhar"),
("driving-licence","Driving Licence","Documents","🚗","Learner licence, DL renewal, duplicate DL aur correction aavedan.","₹249 se","Aadhaar, photo, purana DL (renewal ke liye)","RTO par nirbhar"),
("passport-seva","Passport Seva","Documents","✈️","Passport online form bharna aur appointment booking sahayata.","₹349 se","Aadhaar, janm praman, address proof","Passport office par nirbhar"),
("pm-kisan","PM-Kisan / Kisan Seva","Yojana","🌾","PM-Kisan registration, eKYC jankari, status aur correction sahayata.","₹99 se","Aadhaar, bank passbook, jameen ke kagaj","Sarkari prakriya par nirbhar"),
("e-shram-card","E-Shram Card","Yojana","👷","E-Shram registration, update aur card download.","₹99 se","Aadhaar, bank detail","Turant (online)"),
("pension-yojana","Pension Yojana","Yojana","🧓","Vridha, vidhwa aur divyang pension yojana aavedan aur status check.","₹149 se","Aadhaar, bank passbook, photo, aay praman","Vibhag par nirbhar"),
("sarkari-yojana","Sarkari Yojana Jankari","Yojana","🏛️","Aapke liye kaun si yojana hai — eligibility check aur aavedan sahayata.","₹99 se","Aadhaar, parivar ki jankari","Yojana par nirbhar"),
("scholarship-form","Scholarship Form","Education","🎓","Rajya aur kendra sarkar scholarship form, correction aur status.","₹149 se","Marksheet, Aadhaar, bank passbook, aay praman","Portal ki date par nirbhar"),
("exam-admission-form","Exam / Admission Form","Education","📝","SSC, Railway, Police, Board aur College admission form bharna.","₹149 se","Photo, signature, marksheet, Aadhaar","Portal ki date par nirbhar"),
("ignou-support","IGNOU Support","Education","📚","IGNOU admission, re-registration, assignment, exam form aur grade card sahayata.","₹199 se","Enrollment number, course detail, documents","IGNOU session par nirbhar"),
("result-admit-card","Result / Admit Card","Education","🏆","Admit card, result aur marksheet download karke print dena.","₹49 se","Roll number / registration detail","Turant"),
("train-ticket","Train / Bus / Flight Ticket","Travel","🚆","Ticket booking jankari aur PNR status check sahayata.","Service charge alag","Yatri ki detail, yatra ki date","Seat uplabdhata par nirbhar"),
("bill-payment","Bijli / Mobile / DTH Bill","Banking & Bill","💡","Bijli bill, mobile recharge, DTH aur broadband bill payment.","₹20 se","Consumer number / mobile number","Turant"),
("banking-seva","Banking Seva Jankari","Banking & Bill","🏦","Bank account, balance aur mini statement seva ki jankari (authorized kendra par).","Kendra par","Aadhaar, PAN","Kendra par"),
("resume-cv","Resume / CV Banana","Business","💼","Professional resume, biodata aur cover letter taiyaar karna.","₹149 se","Padhai aur kaam ka anubhav","1 din"),
("excel-data-entry","Excel / Data Entry","Business","📊","Excel sheet banana, data entry, PDF to Excel aur MIS report.","₹199 se","File / data jo sheet me chahiye","Kaam par nirbhar"),
("photo-print","Photo / Print / Scan","Print","🖨️","Passport photo, document print, scan aur lamination (kendra par).","₹30 se","Photo / file","Turant (kendra par)"),
("form-correction","Online Form Correction","Documents","✏️","Galat bhare online form me correction aur dobara submit sahayata.","₹99 se","Application number, sahi documents","Portal par nirbhar"),
]
CATS = []
for s in SERVICES:
    if s[2] not in CATS: CATS.append(s[2])
CAT_SLUG = {c: c.lower().replace(" & ","-").replace(" ","-") for c in CATS}

CSS = """
:root{--blue:#0b4f9c;--sky:#e8f3ff;--green:#078a4b;--orange:#ff7a1a;--ink:#17233b;--mut:#5c6b82;--line:#dbe6f3;--bg:#f7faff}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg)}
a{color:inherit;text-decoration:none}.wrap{max-width:1180px;margin:auto;padding:0 18px}
header{position:sticky;top:0;background:#fff;border-bottom:1px solid var(--line);z-index:10}.nav{display:flex;align-items:center;gap:18px;padding:14px 18px}
.logo{font-size:24px;font-weight:900;color:var(--blue)}.logo span{color:var(--orange)}nav{margin-left:auto;display:flex;gap:16px;font-weight:650;color:var(--mut);flex-wrap:wrap}
.btn{display:inline-block;background:var(--green);color:#fff!important;padding:11px 18px;border-radius:999px;font-weight:800;border:0;cursor:pointer}.btn.blue{background:var(--blue)}.btn.orange{background:var(--orange)}
.hero{background:linear-gradient(135deg,#073b78,#0b6ed1 55%,#0aa06e);color:#fff;padding:56px 0 48px}.hero h1{font-size:clamp(32px,5.5vw,56px);line-height:1.08;margin:10px 0}.hero p{font-size:18px;max-width:780px;color:#e6f2ff;line-height:1.6}
.badge{display:inline-block;background:#ffffff22;border:1px solid #ffffff55;padding:7px 12px;border-radius:999px;font-weight:700}
.search{margin-top:24px;background:#fff;border-radius:16px;padding:8px;display:flex;gap:8px;max-width:760px}.search input{flex:1;border:0;outline:0;font-size:17px;padding:12px;color:var(--ink);min-width:0}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:26px}.stat{background:#ffffff18;border:1px solid #ffffff33;border-radius:16px;padding:16px}.stat b{font-size:25px;display:block}
section{padding:48px 0}h2{font-size:32px;margin:0 0 8px}.sub{color:var(--mut);margin:0 0 22px;font-size:17px;line-height:1.6}
.cats{display:flex;flex-wrap:wrap;gap:9px;margin-bottom:20px}.chip{border:1px solid var(--line);background:#fff;padding:9px 14px;border-radius:999px;cursor:pointer;font-weight:700}.chip.on{background:var(--blue);color:#fff}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.card{background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px;box-shadow:0 8px 24px #0b4f9c0d;display:block}.icon{font-size:32px}.card h3{margin:10px 0 6px;font-size:20px}.card p{color:var(--mut);line-height:1.55}.price{font-weight:900;color:var(--green)}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.step{background:#fff;border-radius:18px;padding:22px;border:1px solid var(--line)}.num{width:42px;height:42px;border-radius:50%;background:var(--sky);color:var(--blue);display:grid;place-items:center;font-weight:900;font-size:20px}
.formbox{background:#fff;border:1px solid var(--line);border-radius:22px;padding:24px;display:grid;grid-template-columns:1fr 1fr;gap:14px}.formbox label{font-weight:750}.formbox input,.formbox select,.formbox textarea{width:100%;margin-top:6px;padding:13px;border:1px solid var(--line);border-radius:12px;font:inherit}.full{grid-column:1/-1}
.warn{background:#fff4e5;border:1px solid #ffd29a;padding:16px;border-radius:16px;line-height:1.6}
.info{background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px;line-height:1.7}.info table{width:100%;border-collapse:collapse}.info td{padding:10px;border-bottom:1px solid var(--line);vertical-align:top}.info td:first-child{font-weight:800;width:34%}
details{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px;margin:10px 0;line-height:1.6}summary{font-weight:850;cursor:pointer}
.crumb{color:var(--mut);font-size:14px;margin-bottom:10px}.crumb a{color:var(--blue);font-weight:700}
footer{background:#0b203d;color:#dbeafe;padding:40px 0;line-height:1.8}footer a{color:#fff;font-weight:650}.fgrid{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:22px}
.toolbox{background:#fff;border:1px solid var(--line);border-radius:20px;padding:24px;line-height:1.6}
.toolbox label{font-weight:750;display:block;margin:12px 0 4px}
.toolbox input,.toolbox select,.toolbox textarea{width:100%;padding:12px;border:1px solid var(--line);border-radius:12px;font:inherit}
.toolbox input[type=range]{padding:0}.toolbox input[type=file]{background:var(--sky)}
.row{display:grid;grid-template-columns:1fr 1fr;gap:14px}.row3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px}
canvas.preview{max-width:100%;border:1px solid var(--line);border-radius:12px;background:#fff}
.out{background:var(--sky);border-radius:14px;padding:16px;font-weight:700;line-height:1.7;margin-top:14px}
@media(max-width:860px){.row,.row3{grid-template-columns:1fr}}
@media print{header,footer,.float,.noprint{display:none!important}body{background:#fff}section{padding:0}}
.float{position:fixed;right:18px;bottom:18px;box-shadow:0 12px 30px #0003;z-index:20}
@media(max-width:860px){nav{display:none}.grid,.steps,.formbox,.fgrid{grid-template-columns:1fr}
.stats{grid-template-columns:1fr 1fr}.stat b{font-size:19px}
.search{flex-direction:column}.search .btn{text-align:center}
.float{right:12px;bottom:12px;padding:11px 16px;font-size:14px}
body{padding-bottom:76px}.nav .btn{margin-left:auto}
.mobilenav{display:flex!important}}
.mobilenav{display:none;gap:8px;padding:10px 16px;background:#0a2547;position:sticky;top:0;z-index:40}
.mobilenav a{flex:1;text-align:center;color:#fff;font-weight:700;font-size:13.5px;
padding:10px 4px;border-radius:10px;background:#ffffff1c}
"""

def wa(text):
    from urllib.parse import quote
    return f"https://wa.me/{CONFIG['whatsapp']}?text={quote(text)}"

def header():
    return f"""<header><div class="wrap nav"><a class="logo" href="index.html">Task<span>Nest</span></a>
<nav><a href="tools.html" style="color:var(--orange)">🛠️ Cyber Cafe Tools</a><a href="services.html">Sabhi Services</a><a href="partner.html">Cyber Cafe Partner</a><a href="guides.html">Guides</a><a href="about.html">About</a><a href="contact.html">Contact</a></nav>
<a class="btn" target="_blank" href="{wa('Namaste TaskNest, mujhe seva ki jankari chahiye.')}">WhatsApp</a></div></header>
<div class="mobilenav"><a href="tools.html">🛠️ Tools</a><a href="services.html">Services</a><a href="partner.html">Partner</a><a href="contact.html">Contact</a></div>"""

def footer():
    cat_links = "".join(f'<a href="category-{CAT_SLUG[c]}.html">{c}</a><br>' for c in CATS)
    top = "".join(f'<a href="{s[0]}.html">{s[1]}</a><br>' for s in SERVICES[:7])
    return f"""<footer><div class="wrap"><div class="fgrid">
<div><b style="color:#fff;font-size:21px">{CONFIG['name']}</b><br>Sabhi CSC / online seva ek jagah.<br>
WhatsApp: {CONFIG['wa_display']}<br>Email: {CONFIG['email']}</div>
<div><b style="color:#fff">Lokpriya Seva</b><br>{top}</div>
<div><b style="color:#fff">Category</b><br>{cat_links}</div>
<div><b style="color:#fff">Company</b><br><a href="about.html">About</a><br><a href="contact.html">Contact</a><br>
<a href="partner.html">Cyber Cafe Partner</a><br><a href="guides.html">Guides</a><br>
<a href="privacy.html">Privacy Policy</a><br><a href="disclaimer.html">Disclaimer</a></div></div>
<p><small>Disclaimer: {CONFIG['name']} ek private assistance service hai, sarkari website ya kisi sarkari vibhag / IGNOU / CSC se sambandhit nahi hai.
Eligibility, approval, sarkari fee aur samay sambandhit authority ke niyamon par nirbhar hai. OTP / password kabhi share na karein.</small></p>
</div></footer>
<a class="btn float" target="_blank" href="{wa('Namaste TaskNest, mujhe seva ki jankari chahiye.')}">💬 WhatsApp Karein</a>"""

def page(title, desc, body):
    return f"""<!doctype html>
<html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | {CONFIG['name']}</title><meta name="description" content="{html.escape(desc)}">
<link rel="stylesheet" href="style.css"></head><body>
{header()}
{body}
{footer()}
</body></html>"""

def card(s):
    return f"""<a class="card" href="{s[0]}.html"><div class="icon">{s[3]}</div><h3>{s[1]}</h3><p>{s[4]}</p>
<div class="price">{s[5]}</div><p style="color:var(--blue);font-weight:800">Detail dekhein →</p></a>"""

def order_form(selected=""):
    opts = "".join(f'<option {"selected" if s[1]==selected else ""}>{s[1]}</option>' for s in SERVICES) + "<option>Doosri Seva</option>"
    return f"""<form class="formbox" onsubmit="return sendOrder(event)">
<label>Aapka naam<input id="oname" required placeholder="Poora naam"></label>
<label>Mobile number<input id="omobile" required inputmode="tel" placeholder="10 digit mobile"></label>
<label>Service<select id="oservice">{opts}</select></label>
<label>State / Jila<input id="oplace" placeholder="Jaise Bihar, Patna"></label>
<label class="full">Kaam ki detail<textarea id="odetail" rows="4" placeholder="Apna kaam short me likhein"></textarea></label>
<div class="full warn">⚠️ <b>Suraksha:</b> Pehle message me Aadhaar/PAN copy, bank detail, password ya OTP na bhejein. Documents tabhi bhejein jab hum confirm karein.</div>
<button class="btn full" type="submit" style="font-size:17px;padding:15px">WhatsApp par enquiry bhejein →</button></form>
<script>
function sendOrder(e){{e.preventDefault();
var msg="Namaste {CONFIG['name']},\\nNaam: "+oname.value+"\\nMobile: "+omobile.value+"\\nService: "+oservice.value+"\\nState/Jila: "+oplace.value+"\\nDetail: "+odetail.value+"\\nKripya documents aur total charge batayein.";
window.open("https://wa.me/{CONFIG['whatsapp']}?text="+encodeURIComponent(msg),"_blank");return false;}}
</script>"""

def service_page(s):
    slug,title,cat,icon,desc,price,docs,time = s
    related = [x for x in SERVICES if x[2]==cat and x[0]!=slug][:3] or SERVICES[:3]
    body = f"""
<div class="hero"><div class="wrap"><div class="crumb" style="color:#cfe6ff"><a style="color:#fff" href="index.html">Home</a> › <a style="color:#fff" href="services.html">Services</a> › <a style="color:#fff" href="category-{CAT_SLUG[cat]}.html">{cat}</a></div>
<span class="badge">{icon} {cat}</span><h1>{title}</h1><p>{desc}</p>
<p><a class="btn orange" target="_blank" href="{wa(f'Namaste TaskNest, mujhe {title} ki seva chahiye. Kripya documents aur total charge batayein.')}">WhatsApp par order karein</a>
&nbsp;<a class="btn blue" href="#order">Form bharein</a></p></div></div>
<section><div class="wrap"><h2>{title} — jankari</h2><p class="sub">Kaam shuru hone se pehle documents, sarkari fee aur hamari seva fee clearly confirm ki jayegi.</p>
<div class="info"><table>
<tr><td>Seva</td><td>{title}</td></tr>
<tr><td>Hamari seva fee</td><td><span class="price">{price}</span> (sarkari fee, yadi lage, alag hogi)</td></tr>
<tr><td>Zaruri documents</td><td>{docs}</td></tr>
<tr><td>Samay</td><td>{time}</td></tr>
<tr><td>Order kaise karein</td><td>WhatsApp par service ka naam aur apna jila bhejein, ya neeche form bharein.</td></tr>
</table></div>
<div class="warn" style="margin-top:16px">⚠️ Ye private assistance service hai, sarkari website nahi. Approval aur final decision sambandhit authority ka hota hai. OTP / password kabhi share na karein.</div>
</div></section>
<section style="background:#fff"><div class="wrap"><h2>Process</h2><div class="steps">
<div class="step"><div class="num">1</div><h3>Enquiry bhejein</h3><p>WhatsApp ya form se {title} ke liye enquiry bhejein.</p></div>
<div class="step"><div class="num">2</div><h3>Documents & charge confirm</h3><p>Hum documents aur total charge pehle batayenge, phir hi kaam shuru hoga.</p></div>
<div class="step"><div class="num">3</div><h3>Receipt milegi</h3><p>Application receipt / acknowledgement WhatsApp par bheji jayegi.</p></div>
</div></div></section>
<section id="order"><div class="wrap"><h2>{title} ke liye order karein</h2><p class="sub">Form bharkar WhatsApp par bhejein.</p>{order_form(title)}</div></section>
<section style="background:#fff"><div class="wrap"><h2>Sambandhit seva</h2><div class="grid">{''.join(card(x) for x in related)}</div></div></section>
<section><div class="wrap"><h2>Aksar puche jaane wale sawal</h2>
<details><summary>{title} ka total charge kitna hoga?</summary><p>Hamari seva fee {price} hai. Sarkari fee yadi lagegi to wo alag se pehle confirm ki jayegi. Bina confirm kiye koi charge nahi lagega.</p></details>
<details><summary>Documents kaise bhejun?</summary><p>Pehle enquiry bhejein. Hum batayenge kaun se documents chahiye ({docs}), phir aap WhatsApp par clear photo/PDF bhej sakte hain.</p></details>
<details><summary>Kya approval ki guarantee hai?</summary><p>Nahi. Hum form sahi bharne aur submit karne me sahayata karte hain. Approval sambandhit authority ke niyamon par nirbhar hai.</p></details>
</div></section>"""
    return page(title, desc, body)

def home():
    chips = '<button class="chip on" onclick="setCat(this,\'Sabhi\')">Sabhi</button>' + "".join(
        f'<button class="chip" onclick="setCat(this,\'{c}\')">{c}</button>' for c in CATS)
    cards = "".join(
        f'<div class="scard" data-cat="{s[2]}" data-text="{(s[1]+" "+s[2]+" "+s[4]).lower()}">{card(s)}</div>' for s in SERVICES)
    body = f"""
<div class="hero"><div class="wrap"><span class="badge">🇮🇳 Sabhi CSC / Online Seva — Ek Hi Website Par</span>
<h1>Sarkari form, certificate, card aur online kaam — sab ek jagah.</h1>
<p>PAN Card, Voter ID, Ayushman Card, Ration Card, Jati–Niwas–Aay, Exam Form, Scholarship, IGNOU, Ticket, Bill Payment aur Excel kaam ke liye asaan online enquiry karein.</p>
<p><a class="btn orange" href="tools.html" style="font-size:17px;padding:14px 24px">🛠️ Cyber Cafe Tools Kholein — Photo, PDF, Print Sab Free</a></p>
<div class="search"><input id="q" placeholder="Service search karein… PAN, IGNOU" oninput="filterCards()"><a class="btn orange" href="#services">Search</a></div>
<div class="stats"><div class="stat"><b>{len(SERVICES)}+</b>Services</div><div class="stat"><b>1</b>Website</div><div class="stat"><b>WhatsApp</b>Order Support</div><div class="stat"><b>Safe</b>OTP Kabhi Nahi</div></div>
</div></div>
<section id="services"><div class="wrap"><h2>Apni seva chunein</h2>
<p class="sub">Har service ke alag page par documents, price aur process diya hai. <a href="services.html" style="color:var(--blue);font-weight:800">Sabhi services dekhein →</a></p>
<div class="cats">{chips}</div><div class="grid" id="grid">{cards}</div><p id="none" style="display:none">Koi service nahi mili. WhatsApp par puchein.</p></div></section>
<section style="background:#fff"><div class="wrap"><h2>Kaam kaise hoga?</h2><p class="sub">Simple 3-step process — bina confusion ke.</p><div class="steps">
<div class="step"><div class="num">1</div><h3>Service chunein</h3><p>Website se service select karke uske page se form bharein ya WhatsApp karein.</p></div>
<div class="step"><div class="num">2</div><h3>Documents & charge confirm</h3><p>Required documents, sarkari fee aur seva fee pehle clearly batayi jayegi.</p></div>
<div class="step"><div class="num">3</div><h3>Receipt / kaam milega</h3><p>Application receipt ya completed file WhatsApp/email par bheji jayegi.</p></div>
</div></div></section>
<section><div class="wrap"><h2>Cyber cafe chalate hain?</h2>
<p class="sub">Apne customers ka Bihar certificate, PAN, Voter ID, IGNOU aur Excel ka back-end kaam humein dein. Customer aapka, kaam hamara.</p>
<a class="btn blue" href="partner.html">Partner banein →</a></div></section>
<section id="order" style="background:#fff"><div class="wrap"><h2>Online order / enquiry</h2>
<p class="sub">Form bharkar WhatsApp par bhejein.</p>{order_form()}</div></section>
<section><div class="wrap"><h2>Aksar puche jaane wale sawal</h2>
<details><summary>Kya ye sarkari website hai?</summary><p>Nahi. Ye private digital seva hai. Approval sambandhit sarkari vibhag ka hota hai.</p></details>
<details><summary>Price pehle kaise pata chalega?</summary><p>Har service ke page par starting price di hai. Sarkari fee aur seva fee alag-alag confirm karke hi kaam shuru hoga.</p></details>
<details><summary>Kya ghar baithe kaam ho jayega?</summary><p>Zyada tar online form ghar baithe ho jate hain. Kuch sevaon me biometric ya kendra par aana zaruri ho sakta hai.</p></details>
</div></section>
<script>
var activeCat='Sabhi';
function setCat(el,c){{activeCat=c;document.querySelectorAll('.chip').forEach(x=>x.classList.remove('on'));el.classList.add('on');filterCards();}}
function filterCards(){{var q=document.getElementById('q').value.toLowerCase();var n=0;
document.querySelectorAll('.scard').forEach(function(d){{var ok=(activeCat=='Sabhi'||d.dataset.cat==activeCat)&&d.dataset.text.includes(q);d.style.display=ok?'':'none';if(ok)n++;}});
document.getElementById('none').style.display=n?'none':'block';}}
</script>"""
    return page("Sabhi CSC Seva Ek Jagah", "PAN, Voter ID, Ayushman, Ration Card, Certificates, Exam Forms, IGNOU, Excel aur sabhi CSC online seva ek hi website par.", body)

def simple(title, desc, inner):
    body = f"""<div class="hero"><div class="wrap"><h1>{title}</h1><p>{desc}</p></div></div>
<section><div class="wrap">{inner}</div></section>"""
    return page(title, desc, body)

GUIDES = [
("guide-bihar-certificate","बिहार जाति, निवास और आय प्रमाण पत्र online कैसे बनवाएँ",
 "RTPS portal par Bihar ke jati, niwas aur aay praman patra ka online aavedan kaise karein — documents, process aur samay.",
 """<div class="info"><h2>Documents</h2><p>Aadhaar card, passport photo, aur yadi purana praman patra ho to wo. Niwas ke liye parivar ke kisi sadasya ka purana niwas praman sahayak hota hai.</p>
 <h2>Process</h2><p>1. RTPS portal par aavedan bhara jata hai.<br>2. Application number milta hai, jisse status check hota hai.<br>
 3. Jaanch ke baad praman patra online download hota hai. Aam taur par 7–21 din lag sakte hain, ye vibhag par nirbhar hai.</p>
 <h2>Dhyan dein</h2><p>Naam aur janm tithi Aadhaar se match honi chahiye, warna correction me samay lagta hai. OTP kisi ke saath share na karein.</p>
 <p><a class="btn" href="jati-niwas-aay.html">Is seva ke liye order karein →</a></p></div>"""),
("guide-excel-business","Excel Data Cleaning: Chhote Business ke liye Practical Guide",
 "Business data ko Excel me surakshit tareeke se saaf karein — extra space, duplicate aur galat format theek karein.",
 """<div class="info"><h2>Pehle backup</h2><p>Original file ki copy hamesha alag rakhein, kaam copy par karein.</p>
 <h2>Aam safai</h2><p>TRIM se extra space hatayein, duplicate rows check karein, date aur amount ka format ek jaisa karein, aur har column ka naam saaf rakhein.</p>
 <h2>Check</h2><p>Total aur row count pehle-baad me milayein, taaki koi data galti se na hate.</p>
 <p><a class="btn" href="excel-data-entry.html">Excel seva ke liye order karein →</a></p></div>"""),
("guide-ignou-admission","IGNOU Admission aur Re-Registration Guide",
 "IGNOU me naya admission, re-registration, assignment aur exam form — kya-kya chahiye aur kab karein.",
 """<div class="info"><h2>Naya admission</h2><p>Course chunein, qualification ke documents aur photo-signature taiyaar rakhein. Session ki last date IGNOU portal par check karein.</p>
 <h2>Re-registration</h2><p>Har semester/session me agle semester ke liye re-registration zaruri hai, warna padhai ruk sakti hai.</p>
 <h2>Assignment aur exam form</h2><p>Assignment samay par jama karein aur exam form (TEE) ki date miss na karein.</p>
 <p><a class="btn" href="ignou-support.html">IGNOU sahayata ke liye order karein →</a></p></div>"""),
]

def build():
    out = {}
    out["style.css"] = CSS
    out["index.html"] = home()
    # all services
    body = f"""<div class="hero"><div class="wrap"><h1>Sabhi Services</h1><p>{len(SERVICES)} sevaein — har seva ka alag page, documents aur price ke saath.</p></div></div>
<section><div class="wrap"><div class="cats">{''.join(f'<a class="chip" href="category-{CAT_SLUG[c]}.html">{c}</a>' for c in CATS)}</div>
<div class="grid">{''.join(card(s) for s in SERVICES)}</div></div></section>"""
    out["services.html"] = page("Sabhi Services", "TaskNest ki sabhi CSC aur online sevaein ek jagah.", body)
    # category pages
    for c in CATS:
        items = [s for s in SERVICES if s[2]==c]
        body = f"""<div class="hero"><div class="wrap"><div class="crumb" style="color:#cfe6ff"><a style="color:#fff" href="index.html">Home</a> › <a style="color:#fff" href="services.html">Services</a></div>
<h1>{c} Sevaein</h1><p>{c} se judi sabhi sevaein ek jagah.</p></div></div>
<section><div class="wrap"><div class="grid">{''.join(card(s) for s in items)}</div></div></section>"""
        out[f"category-{CAT_SLUG[c]}.html"] = page(f"{c} Services", f"{c} category ki sabhi sevaein — TaskNest Digital Service.", body)
    # service pages
    for s in SERVICES:
        out[f"{s[0]}.html"] = service_page(s)
    # static pages
    out["about.html"] = simple("About TaskNest", "Different tasks. A clearer place to start.",
        f"""<div class="info"><p>{CONFIG['name']} ek private digital assistance service hai. Hum Excel/business support,
        citizen-service applications (PAN, Voter ID, Bihar certificates, Ayushman aadi) aur IGNOU guidance ek hi jagah dete hain.</p>
        <p>Hamara tareeka simple hai: pehle service aur documents confirm, phir charge confirm, phir kaam — aur receipt WhatsApp par.</p>
        <p>Ye sarkari website nahi hai aur kisi sarkari vibhag, CSC ya IGNOU se sambandhit nahi hai. Approval sambandhit authority ka hota hai.</p>
        <p><a class="btn" href="services.html">Services dekhein →</a></p></div>""")
    out["contact.html"] = simple("Contact Karein", "WhatsApp ya email se sampark karein. Pehle message me sirf service ka naam aur short detail bhejein.",
        f"""<div class="info"><table>
        <tr><td>WhatsApp</td><td><a href="{wa('Namaste TaskNest, mujhe seva ki jankari chahiye.')}" target="_blank" style="color:var(--blue);font-weight:800">{CONFIG['wa_display']}</a></td></tr>
        <tr><td>Email</td><td>{CONFIG['email']}</td></tr>
        <tr><td>Samay</td><td>Subah 9 baje – Raat 9 baje (sabhi din)</td></tr>
        <tr><td>Seva ka tarika</td><td><b>Sirf Online</b> — hamari koi physical dukaan nahi hai. Saara kaam WhatsApp/email se ghar baithe hota hai.</td></tr></table>
        <div class="warn" style="margin-top:16px">⚠️ Aadhaar/PAN copy, bank detail, password ya OTP pehle message me na bhejein.</div></div>
        <h2 style="margin-top:34px">Enquiry form</h2>{order_form()}""")
    out["partner.html"] = simple("Cyber Cafe Partner Banein", "Aap customer lein, back-end kaam hum karein.",
        f"""<div class="steps">
        <div class="step"><div class="num">1</div><h3>Aap customer lein</h3><p>Cafe par aane wale customer ka certificate, form aur IGNOU kaam aap lein.</p></div>
        <div class="step"><div class="num">2</div><h3>Hum back-end kaam karein</h3><p>Scope aur charge WhatsApp par pehle confirm hoga, phir kaam hoga.</p></div>
        <div class="step"><div class="num">3</div><h3>Kaam aapko wapas</h3><p>Completed form aur receipt aapko ya customer ko, jaise aap chahein.</p></div></div>
        <div class="info" style="margin-top:20px"><p>Partner charge aur margin seedha WhatsApp par tay hota hai. Customer ka OTP/password kabhi share na karein.</p>
        <p><a class="btn" target="_blank" href="{wa('Namaste TaskNest, main cyber cafe partner banna chahta hoon. Meri cafe ka naam aur jila: ')}">WhatsApp par partner banein →</a></p></div>""")
    out["privacy.html"] = simple("Privacy Policy", "Aapki jankari kaise use hoti hai.",
        """<div class="info"><p>WhatsApp/email par jo jankari aap bhejte hain, wo sirf aapke kaam ke liye use hoti hai. Hum aapke documents kisi teesre paksh ko nahi bechte.</p>
        <p>Kaam poora hone ke baad aap apne documents delete karne ko keh sakte hain. OTP/password hum kabhi nahi mangte.</p>
        <p>Sawal ho to support@tasknest.me par likhein.</p></div>""")
    out["disclaimer.html"] = simple("Disclaimer", "Seva ki seema aur shartein.",
        """<div class="info"><p>TaskNest Digital Service ek independent private assistance service hai. Ye sarkari website nahi hai aur kisi sarkari vibhag, CSC, IGNOU ya bank se sambandhit nahi hai.</p>
        <p>Eligibility, approval, sarkari fee aur samay sambandhit authority ke niyamon par nirbhar hai. Approval ya completion date ki guarantee nahi di ja sakti.</p>
        <p>Hamari seva fee aur sarkari fee alag-alag hain aur kaam se pehle confirm ki jati hain.</p></div>""")
    # guides
    gc = "".join(f'<a class="card" href="{g[0]}.html"><div class="icon">📖</div><h3>{g[1]}</h3><p>{g[2]}</p><p style="color:var(--blue);font-weight:800">Padhein →</p></a>' for g in GUIDES)
    out["guides.html"] = simple("Guides & Articles", "Excel, business data aur Bihar certificates par practical guides.",
        f'<div class="grid">{gc}</div>')
    for slug,title,desc,inner in GUIDES:
        out[f"{slug}.html"] = simple(title, desc, inner)
    # sitemap + robots
    urls = "".join(f"<url><loc>{CONFIG['domain']}/{f}</loc></url>\n" for f in sorted(out) if f.endswith(".html"))
    out["sitemap.xml"] = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'
    out["robots.txt"] = f"User-agent: *\nAllow: /\nSitemap: {CONFIG['domain']}/sitemap.xml\n"
    for name, content in out.items():
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), name), "w", encoding="utf-8") as fh:
            fh.write(content)
    print(f"{len(out)} files generated")
    return sorted(out)

if __name__ == "__main__":
    for f in build(): print(f)
