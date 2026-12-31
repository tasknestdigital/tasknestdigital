#!/usr/bin/env python3
"""TaskNest Cyber Cafe Tools — client-side tools (file browser me hi process hoti hai, server par upload nahi).
Run after build_site.py:  python3 build_tools.py
"""
import os
WA = "https://wa.me/919776986830?text=Namaste%20TaskNest%2C%20mujhe%20cyber%20cafe%20tools%20ki%20jankari%20chahiye."

TOOLS = [
 ("qr-print","QR Se Print System","🖨️","Customer QR scan karke phone se file bheje, payment kare aur print nikle — dukaan ka QR poster, customer page aur dashboard.","Print"),
 ("background-remove","AI Background Remove","✨","Photo ka background apne aap hatakar safed/neela karein — passport photo ke liye.","AI Tools"),
 ("auto-id-crop","Auto ID Card Crop","✂️","Aadhaar/PAN card ki photo apne aap crop aur saaf kare, PVC print ke liye.","AI Tools"),
 ("ocr-text","OCR — Photo se Text","🔍","Screenshot/document ka Hindi-English text pehchankar badalne layak banayein.","AI Tools"),
 ("bill-maker","Bill Maker","🧾","Dukaan ka bill banayein — item, GST, kul rakam apne aap, print/PDF.","Document"),
 ("passport-photo","Passport Photo Maker","📸","Photo upload karke passport size photo aur 4/6/8/12 copy wali print sheet banayein.","Photo"),
 ("photo-resize-kb","Photo / Signature Resize (KB me)","🗜️","Exam form ke liye photo/signature ko exact size (px) aur KB me chhota karein.","Photo"),
 ("image-merge","Photo Merge / Join","🧩","Kai photo ko ek photo me jodein — upar-neeche, side-by-side ya grid me.","Photo"),
 ("image-convert","Photo Convert / Edit","🎨","JPG/PNG/WebP badlein, rotate, flip, black-white, brightness-contrast theek karein.","Photo"),
 ("image-to-pdf","Photo se PDF","📄","Kai photo/scan ko ek PDF file me badlein, A4 size me.","PDF"),
 ("pdf-tools","PDF Merge / Split / Rotate","📚","Kai PDF jodein, PDF ke page alag karein, ya page ghumayein.","PDF"),
 ("pdf-to-image","PDF se Photo (JPG)","🖼️","PDF ke har page ko JPG photo me badlein.","PDF"),
 ("id-card-print","Aadhaar / PAN Card Print","🪪","Card ke front-back photo ko A4 par PVC size me print layout banayein.","Print"),
 ("resume-maker","Resume / Biodata Maker","💼","Form bharkar professional resume banayein aur print karein.","Document"),
 ("letter-generator","Application / Letter Generator","✉️","School, bank, ration aadi ke liye Hindi application taiyaar karein.","Document"),
 ("qr-generator","QR Code Generator","🔳","UPI, website, WhatsApp ya kisi text ka QR code banayein.","Utility"),
 ("calculator","Age / EMI / GST Calculator","🧮","Umar, loan EMI, GST aur percentage ki ganana karein.","Utility"),
 ("govt-links","Sarkari Portal Links","🏛️","PAN, Voter, Ayushman, RTPS, IGNOU, SSC aadi sabhi official portal ek jagah.","Utility"),
]

def header():
    return f"""<header><div class="wrap nav"><a class="logo" href="index.html">Task<span>Nest</span></a>
<nav><a href="tools.html" style="color:var(--orange)">🛠️ Cyber Cafe Tools</a><a href="services.html">Sabhi Services</a><a href="partner.html">Cyber Cafe Partner</a><a href="guides.html">Guides</a><a href="contact.html">Contact</a></nav>
<a class="btn" target="_blank" href="{WA}">WhatsApp</a></div></header>"""

def footer():
    links = "".join(f'<a href="{t[0]}.html">{t[1]}</a><br>' for t in TOOLS[:7])
    return f"""<footer><div class="wrap"><div class="fgrid">
<div><b style="color:#fff;font-size:21px">TaskNest Digital Service</b><br>Cyber cafe ke sabhi kaam ek website par.<br>WhatsApp: +91 9776986830<br>Email: support@tasknest.me</div>
<div><b style="color:#fff">Lokpriya Tools</b><br>{links}</div>
<div><b style="color:#fff">Sabhi Tools</b><br><a href="tools.html">Tools Home</a><br><a href="govt-links.html">Sarkari Portal Links</a><br><a href="partner.html">Cyber Cafe Partner</a></div>
<div><b style="color:#fff">Company</b><br><a href="about.html">About</a><br><a href="contact.html">Contact</a><br><a href="privacy.html">Privacy Policy</a><br><a href="disclaimer.html">Disclaimer</a></div></div>
<p><small>Saare tools aapke browser me chalte hain — photo/PDF server par upload nahi hoti. TaskNest ek private digital seva hai, sarkari website nahi. OTP/password kabhi share na karein.</small></p>
</div></footer>
<a class="btn float" target="_blank" href="{WA}">💬 WhatsApp Karein</a>"""

APP_CSS = """
:root{--ink:#0f1e33;--blue:#0b4f9c;--orange:#ff7a1a;--green:#078a4b;--mut:#5b6b82;--line:#dbe4f0;--bg:#eef3f9}
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,'Segoe UI',Arial,sans-serif;background:var(--bg);color:var(--ink)}
a{text-decoration:none;color:inherit}
.topbar{position:sticky;top:0;z-index:50;background:#0a2547;color:#fff;display:flex;align-items:center;gap:18px;padding:10px 22px;box-shadow:0 2px 14px #0a254733}
.topbar .logo{font-size:23px;font-weight:900;letter-spacing:-.5px}.topbar .logo span{color:var(--orange)}
.topbar .tag{font-size:12.5px;color:#b9d2f2;border-left:1px solid #ffffff33;padding-left:16px}
.topbar nav{margin-left:auto;display:flex;gap:6px;align-items:center;flex-wrap:wrap}
.topbar nav a{color:#dceaff;font-size:14px;font-weight:600;padding:8px 12px;border-radius:9px}
.topbar nav a:hover{background:#ffffff1c;color:#fff}
.topbar .wa{background:#22c55e!important;color:#fff!important}
.shell{display:flex;max-width:1440px;margin:0 auto;min-height:calc(100vh - 57px)}
.sidebar{width:272px;flex:0 0 272px;background:#fff;border-right:1px solid var(--line);padding:18px 14px;position:sticky;top:57px;height:calc(100vh - 57px);overflow-y:auto}
.sidebar h4{margin:16px 8px 7px;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--mut)}
.sidebar h4:first-child{margin-top:2px}
.side-link{display:flex;align-items:center;gap:10px;padding:9px 10px;border-radius:10px;font-size:14.5px;font-weight:600;color:#24344d}
.side-link:hover{background:#eef4fc}
.side-link.on{background:linear-gradient(90deg,#0b4f9c,#1273d6);color:#fff;box-shadow:0 4px 14px #0b4f9c40}
.side-link .ic{width:30px;height:30px;flex:0 0 30px;display:grid;place-items:center;background:#eef4fc;border-radius:8px;font-size:16px}
.side-link.on .ic{background:#ffffff2b}
.main{flex:1;min-width:0;padding:26px 30px 60px}
.crumb{font-size:13px;color:var(--mut);margin-bottom:8px}.crumb a{color:var(--blue);font-weight:600}
html{scroll-behavior:smooth}section,[id]{scroll-margin-top:84px}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:6px 0 4px}
.step{background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px;box-shadow:0 6px 22px #0b4f9c0d}
.step .num{width:40px;height:40px;border-radius:50%;background:linear-gradient(135deg,#0b4f9c,#1273d6);color:#fff;font-weight:900;font-size:18px;display:grid;place-items:center;margin-bottom:10px}
.step h3{margin:0 0 6px;font-size:16px}.step p{margin:0;color:var(--mut);font-size:13.5px;line-height:1.55}
@media(max-width:900px){.steps{grid-template-columns:1fr}}
.card{display:flex;flex-direction:column;height:100%}.card p:last-child{margin-top:auto;padding-top:10px}
.side-link{font-size:13.5px;padding:8px 9px}.side-link .ic{width:27px;height:27px;flex-basis:27px;font-size:14px}
.main h1{font-size:30px;margin:0 0 6px;letter-spacing:-.5px}
.lead{color:var(--mut);font-size:15.5px;margin:0 0 14px;max-width:820px;line-height:1.55}
.badge{display:inline-block;background:#e7f7ee;color:#056b39;border:1px solid #b9e8cc;font-size:12.5px;font-weight:700;padding:5px 12px;border-radius:999px;margin-bottom:20px}
.toolbox{background:#fff;border:1px solid var(--line);border-radius:18px;padding:24px;box-shadow:0 10px 34px #0b4f9c12}
.toolbox label{display:block;font-weight:700;font-size:14px;margin:0 0 14px;color:#24344d}
.toolbox input,.toolbox select,.toolbox textarea{width:100%;margin-top:6px;padding:11px 13px;border:1.5px solid var(--line);border-radius:11px;font-size:15px;font-family:inherit;background:#fbfdff}
.toolbox input[type=file]{padding:14px;border-style:dashed;background:#f4f9ff;cursor:pointer}
.toolbox input[type=range]{padding:0;border:none;background:none;accent-color:var(--blue)}
.toolbox input:focus,.toolbox select:focus,.toolbox textarea:focus{outline:2px solid #1273d655;border-color:#1273d6}
.row{display:grid;grid-template-columns:1fr 1fr;gap:16px}.row3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px}
.btn{display:inline-block;background:var(--green);color:#fff;border:none;padding:12px 22px;border-radius:12px;font-size:15px;font-weight:800;cursor:pointer;font-family:inherit;margin:4px 6px 4px 0;box-shadow:0 5px 16px #078a4b33}
.btn:hover{filter:brightness(1.08)}.btn:disabled{opacity:.55;cursor:wait}
.btn.blue{background:var(--blue);box-shadow:0 5px 16px #0b4f9c33}
.btn.orange{background:var(--orange);box-shadow:0 5px 16px #ff7a1a33}
.out{background:#eaf4ff;border:1px solid #bcd8fb;color:#0a3f7c;padding:13px 16px;border-radius:12px;font-weight:600;margin:14px 0;line-height:1.5}
.warn{background:#fff7e8;border:1px solid #ffd9a3;color:#7a4a00;padding:14px 16px;border-radius:12px;line-height:1.55}
.info{background:#fff;border:1px solid var(--line);border-radius:18px;padding:24px;box-shadow:0 10px 34px #0b4f9c12}
.info table{width:100%;border-collapse:collapse}.info td{padding:9px 10px;border-bottom:1px solid var(--line)}
.preview{max-width:100%;max-height:78vh;object-fit:contain;border:1px solid var(--line);border-radius:14px;background:#fff}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:16px}
.card{display:block;background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px;box-shadow:0 6px 22px #0b4f9c0d;transition:.15s}
.card:hover{transform:translateY(-3px);box-shadow:0 14px 32px #0b4f9c1f;border-color:#bcd8fb}
.card .icon{width:48px;height:48px;display:grid;place-items:center;font-size:24px;background:#eef4fc;border-radius:13px;margin-bottom:12px}
.card h3{margin:0 0 6px;font-size:16.5px}.card p{margin:0;color:var(--mut);font-size:13.5px;line-height:1.5}
.search input{width:100%;padding:15px 18px;border:1.5px solid var(--line);border-radius:14px;font-size:16px;font-family:inherit;background:#fff}
.cats{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 20px}
.chip{border:1.5px solid var(--line);background:#fff;padding:8px 16px;border-radius:999px;font-weight:700;font-size:13.5px;cursor:pointer;font-family:inherit;color:#24344d}
.chip.on{background:var(--blue);color:#fff;border-color:var(--blue)}
.appfoot{border-top:1px solid var(--line);background:#fff;padding:20px 30px;color:var(--mut);font-size:13px;line-height:1.6}
.appfoot a{color:var(--blue);font-weight:600}
@media(max-width:900px){.topbar{flex-wrap:wrap;padding:10px 14px;gap:8px}.topbar nav{margin-left:auto}.topbar nav a{display:none}.topbar nav a:first-child,.topbar nav a.wa{display:inline-block;padding:9px 13px;font-size:13.5px}.toolbox{padding:18px 14px}.btn{width:100%;text-align:center;margin:5px 0}.shell{flex-direction:column}
.sidebar{width:100%;flex:none;position:static;height:auto;display:flex;overflow-x:auto;gap:6px;padding:12px;-webkit-mask-image:linear-gradient(90deg,#000 88%,transparent);mask-image:linear-gradient(90deg,#000 88%,transparent);scrollbar-width:none}.sidebar::-webkit-scrollbar{display:none}
.sidebar h4{display:none}.side-link{white-space:nowrap;padding:7px 12px 7px 7px;border:1px solid var(--line)}
.main{padding:20px 16px 50px}.main h1{font-size:24px}
.row,.row3{grid-template-columns:1fr}.topbar .tag{display:none}}

@keyframes fadeUp{from{opacity:.35;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes popIn{from{opacity:.4;transform:scale(.985)}to{opacity:1;transform:scale(1)}}
@keyframes slideIn{from{opacity:0;transform:translateX(-16px)}to{opacity:1;transform:none}}
@keyframes shimmer{from{background-position:-200% 0}to{background-position:200% 0}}
@keyframes pulseGlow{0%,100%{box-shadow:0 5px 16px #078a4b33}50%{box-shadow:0 5px 26px #078a4b66}}
.main h1,.main .lead,.main .badge{animation:fadeUp .45s ease both}
.main .lead{animation-delay:.06s}.main .badge{animation-delay:.12s}
.toolbox,.info{animation:fadeUp .5s ease .15s both}
.sidebar{animation:slideIn .4s ease both}
.side-link{transition:all .18s ease}.side-link:hover{transform:translateX(4px)}
.card{animation:popIn .45s ease both}
.grid .card:nth-child(2){animation-delay:.05s}.grid .card:nth-child(3){animation-delay:.1s}
.grid .card:nth-child(4){animation-delay:.15s}.grid .card:nth-child(5){animation-delay:.2s}
.grid .card:nth-child(6){animation-delay:.25s}.grid .card:nth-child(n+7){animation-delay:.3s}
.btn{transition:all .18s ease;position:relative;overflow:hidden}
.btn:hover{transform:translateY(-2px)}.btn:active{transform:scale(.97)}
.btn:not(:disabled){animation:pulseGlow 2.6s ease infinite}
.toolbox input,.toolbox select,.toolbox textarea{transition:border-color .18s ease,box-shadow .18s ease}
.toolbox input[type=file]:hover{border-color:#1273d6;background:#eaf4ff}
.out{animation:popIn .35s ease both}
.preview{animation:popIn .4s ease both}
.chip{transition:all .18s ease}.chip:hover{transform:translateY(-2px)}
.topbar nav a{transition:background .18s ease}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
@media print{.topbar,.sidebar,.appfoot,.noprint{display:none!important}.shell{display:block}.main{padding:0}}
"""

def sidebar(active_title):
    cats = []
    for t in TOOLS:
        if t[4] not in cats: cats.append(t[4])
    html = ""
    for c in cats:
        html += f"<h4>{c}</h4>"
        for t in TOOLS:
            if t[4] != c: continue
            on = " on" if active_title.startswith(t[1]) else ""
            html += f'<a class="side-link{on}" href="{t[0]}.html"><span class="ic">{t[2]}</span>{t[1]}</a>'
    return html

def page(title, desc, body, scripts="", badge="🔒 File browser me hi process hoti hai — server par upload nahi hoti"):
    return f"""<!doctype html>
<html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} — Free Online Tool | TaskNest</title><meta name="description" content="{desc}">
<style>{APP_CSS}</style>{scripts}</head><body>
<div class="topbar"><a class="logo" href="index.html">Task<span>Nest</span></a>
<span class="tag">Cyber Cafe Tools — sabhi kaam ek jagah</span>
<nav><a href="tools.html">🛠️ Sabhi Tools</a><a href="services.html">Services</a><a href="partner.html">Partner</a><a href="contact.html">Contact</a>
<a class="wa" target="_blank" href="{WA}">WhatsApp</a></nav></div>
<div class="shell">
<aside class="sidebar">{sidebar(title)}</aside>
<main class="main">
<div class="crumb"><a href="index.html">Home</a> › <a href="tools.html">Cyber Cafe Tools</a></div>
<h1>{title}</h1><p class="lead">{desc}</p>
{f'<span class="badge">{badge}</span>' if badge else ""}
{body}
</main></div>
<div class="appfoot"><b>TaskNest Digital Service</b> · WhatsApp: +91 9776986830 · Email: support@tasknest.me ·
<a href="about.html">About</a> · <a href="privacy.html">Privacy</a> · <a href="disclaimer.html">Disclaimer</a><br>
TaskNest ek private digital seva hai, sarkari website nahi. OTP/password kabhi share na karein.</div>
</body></html>"""

DL = """
function downloadURL(url,name){var a=document.createElement('a');a.href=url;a.download=name;a.click();}
function isHeic(file){return /\\.(heic|heif)$/i.test(file.name||'')||file.type=='image/heic'||file.type=='image/heif';}
function heicToJpeg(file){return new Promise(function(resolve,reject){
function convert(){heic2any({blob:file,toType:'image/jpeg',quality:0.92}).then(function(b){
resolve(Array.isArray(b)?b[0]:b);}).catch(reject);}
if(window.heic2any){convert();return;}
var sc=document.createElement('script');
sc.src='https://cdn.jsdelivr.net/npm/heic2any@0.0.4/dist/heic2any.min.js';
sc.onload=convert;sc.onerror=reject;document.head.appendChild(sc);});}

function deskewCrop(img,margin){
margin=(margin===undefined?6:margin);
// chhoti copy par card ka jhukav (angle) pehchanein
var sw=320,sh=Math.round(img.height*sw/img.width);
var sc=document.createElement('canvas');sc.width=sw;sc.height=sh;
var sx=sc.getContext('2d');sx.drawImage(img,0,0,sw,sh);
var d=sx.getImageData(0,0,sw,sh).data;
var gray=new Float32Array(sw*sh),hist=new Array(256).fill(0);
for(var i=0;i<sw*sh;i++){var g=0.299*d[i*4]+0.587*d[i*4+1]+0.114*d[i*4+2];
gray[i]=g;hist[Math.round(g)]++;}
var total=sw*sh,sum=0;for(var t=0;t<256;t++)sum+=t*hist[t];
var sumB=0,wB=0,maxVar=0,thr=127;
for(var t=0;t<256;t++){wB+=hist[t];if(!wB)continue;var wF=total-wB;if(!wF)break;
sumB+=t*hist[t];var mB=sumB/wB,mF=(sum-sumB)/wF;
var v=wB*wF*(mB-mF)*(mB-mF);if(v>maxVar){maxVar=v;thr=t;}}
// har angle par ujle hisse ki kataar (row) kitni saaf banti hai, wahi sahi jhukav
var bestAngle=0,bestScore=-1;
for(var deg=-24;deg<=24;deg+=1){
var rad=deg*Math.PI/180,cos=Math.cos(rad),sin=Math.sin(rad);
var rows={};
for(var y=0;y<sh;y++)for(var x=0;x<sw;x++){
if(gray[y*sw+x]>thr){var ry=Math.round(-x*sin+y*cos);rows[ry]=(rows[ry]||0)+1;}}
var score=0;for(var k in rows)score+=rows[k]*rows[k];
if(score>bestScore){bestScore=score;bestAngle=deg;}}
// poori photo ko sahi angle par ghumayein
var rad=bestAngle*Math.PI/180;
var rw=Math.round(Math.abs(img.width*Math.cos(rad))+Math.abs(img.height*Math.sin(rad)));
var rh=Math.round(Math.abs(img.width*Math.sin(rad))+Math.abs(img.height*Math.cos(rad)));
var rc=document.createElement('canvas');rc.width=rw;rc.height=rh;
var rx=rc.getContext('2d');rx.fillStyle='#111';rx.fillRect(0,0,rw,rh);
rx.translate(rw/2,rh/2);rx.rotate(-rad);rx.drawImage(img,-img.width/2,-img.height/2);
// ghumi photo me card/kagaz ka hissa dhoondhein
var sw2=400,sh2=Math.round(rh*sw2/rw);
var sc2=document.createElement('canvas');sc2.width=sw2;sc2.height=sh2;
var sx2=sc2.getContext('2d');sx2.drawImage(rc,0,0,sw2,sh2);
var d2=sx2.getImageData(0,0,sw2,sh2).data;
var rowCount=new Array(sh2).fill(0),colCount=new Array(sw2).fill(0);
for(var y=0;y<sh2;y++)for(var x=0;x<sw2;x++){
var i=(y*sw2+x)*4,g=0.299*d2[i]+0.587*d2[i+1]+0.114*d2[i+2];
if(g>thr){rowCount[y]++;colCount[x]++;}}
function bounds(counts,size,total2){var lo=0,hi=size-1;
while(lo<size&&counts[lo]<total2*0.22)lo++;
while(hi>0&&counts[hi]<total2*0.22)hi--;return[lo,hi];}
var yb=bounds(rowCount,sh2,sw2),xb=bounds(colCount,sw2,sh2);
var scale=rw/sw2,m=margin;
var X=Math.max(0,(xb[0]-m)*scale),Y=Math.max(0,(yb[0]-m)*scale);
var W=Math.min(rw-X,(xb[1]-xb[0]+2*m)*scale);
var H=Math.min(rh-Y,(yb[1]-yb[0]+2*m)*scale);
var c=document.createElement('canvas');c.width=Math.max(10,Math.round(W));
c.height=Math.max(10,Math.round(H));
var ctx=c.getContext('2d');ctx.filter='brightness(105%) contrast(110%)';
ctx.drawImage(rc,X,Y,W,H,0,0,c.width,c.height);ctx.filter='none';
c.dataset.angle=bestAngle;return c;}
function loadImg(file,cb){
function show(blob){
if(window.createImageBitmap){createImageBitmap(blob,{imageOrientation:'from-image'})
.then(function(bmp){cb(bmp);}).catch(function(){fallback();});}
else fallback();
function fallback(){var img=new Image();
img.onload=function(){cb(img)};
img.onerror=function(){alert('Ye photo khul nahi payi. JPG/PNG photo try karein.');};
img.src=URL.createObjectURL(blob);}}
if(isHeic(file)){heicToJpeg(file).then(show).catch(function(){
alert('HEIC photo convert nahi ho payi. Internet check karke dobara try karein.');});}
else show(file);}
"""

PAGES = {}

PAGES["tools.html"] = None  # built below

def hub():
    cats = []
    for t in TOOLS:
        if t[4] not in cats: cats.append(t[4])
    chips = '<button class="chip on" onclick="setCat(this,\'Sabhi\')">Sabhi</button>' + "".join(
        f'<button class="chip" onclick="setCat(this,\'{c}\')">{c}</button>' for c in cats)
    cards = "".join(
        f'<div class="tcard" data-cat="{t[4]}" data-text="{(t[1]+" "+t[3]).lower()}"><a class="card" href="{t[0]}.html"><div class="icon">{t[2]}</div><h3>{t[1]}</h3><p>{t[3]}</p><p style="color:var(--blue);font-weight:800">Tool kholein →</p></a></div>' for t in TOOLS)
    body = f"""
<div class="search" style="margin:0 0 22px;box-shadow:0 8px 24px #0b4f9c14"><input id="q" placeholder="Tool search karein… passport, pdf" oninput="filterCards()"></div>
<div class="cats">{chips}</div><div class="grid">{cards}</div>
<div class="warn" id="none" style="display:none;margin-top:18px">😕 Is naam ka koi tool nahi mila. Doosra shabd try karein — jaise <b>photo</b>, <b>pdf</b>, <b>card</b>, <b>bill</b>.</div>
<div class="warn" style="margin-top:24px">🔒 <b>Privacy:</b> Saare tools aapke browser me chalte hain. Customer ki photo/PDF kisi server par upload nahi hoti, isliye Aadhaar/PAN jaise document bhi surakshit tareeke se print layout me lagaye ja sakte hain.</div>
<script>
var activeCat='Sabhi';
function setCat(el,c){{activeCat=c;document.querySelectorAll('.chip').forEach(x=>x.classList.remove('on'));el.classList.add('on');filterCards();}}
function filterCards(){{var q=document.getElementById('q').value.toLowerCase();
var n=0;document.querySelectorAll('.tcard').forEach(function(d){{var ok=(activeCat=='Sabhi'||d.dataset.cat==activeCat)&&d.dataset.text.includes(q);d.style.display=ok?'':'none';if(ok)n++;}});
document.getElementById('none').style.display=n?'none':'block';}}
</script>"""
    return page("Cyber Cafe Tools — Sabhi Kaam Ek Website Par",
                "Passport photo, photo merge, PDF merge/split, card print, resume, QR code aur sarkari portal links — cyber cafe ka lagbhag har kaam ek hi website par, bilkul free.",
                body)

# ---------- Passport Photo ----------
PAGES["passport-photo.html"] = page("Passport Photo Maker",
 "Photo se passport size photo (35×45 mm) banayein — photo ko ungli/mouse se ghaseetkar sahi jagah rakhein, naam-date jodein aur print sheet nikalein.",
 f"""<div class="toolbox">
<label>Photo chunein<input type="file" id="file" accept="image/*,.heic,.heif"></label>
<div class="row"><div>
<label>Photo size<select id="psize" onchange="setSize()">
<option value="413,531" selected>Passport — 35×45 mm</option>
<option value="600,600">Square — 2×2 inch (visa/form)</option>
<option value="236,295">Stamp size — 20×25 mm</option>
<option value="350,450">Exam form — 3.5×4.5 cm</option></select></label>
<label>Zoom<input type="range" id="zoom" min="100" max="350" value="100"></label>
<label>Brightness<input type="range" id="br" min="50" max="150" value="100"></label>
<label>Contrast<input type="range" id="ct" min="50" max="150" value="100"></label></div>
<div>
<label>Naam (photo ke neeche, optional)<input id="pname" placeholder="Jaise Ramesh Kumar" oninput="draw()"></label>
<label>Date (optional)<input id="pdate" placeholder="Jaise 31/12/2026" oninput="draw()"></label>
<label>Paper size<select id="paper"><option value="4x6" selected>4×6 inch Photo Paper</option>
<option value="a4">A4 Paper</option></select></label>
<label>Sheet me copies<select id="copies"><option>4</option><option selected>8</option>
<option>6</option><option>12</option><option>16</option></select></label></div></div>
<p style="text-align:center"><canvas id="cv" class="preview" width="413" height="531"
style="width:min(260px,80vw);touch-action:none;cursor:grab"></canvas></p>
<p style="text-align:center;color:var(--mut)">👆 Photo ko <b>ghaseetkar (drag)</b> sahi jagah rakhein. Zoom slider se bada-chhota karein.</p>
<p style="text-align:center">
<button class="btn" onclick="dlSingle()">Single Photo Download</button>
<button class="btn blue" onclick="dlSheet()">Print Sheet Download</button>
<button class="btn orange" onclick="printSheet()">🖨️ Sheet Print Karein</button></p>
<p style="text-align:center"><a class="btn blue" href="background-remove.html">Pehle Background Safed/Neela Karein →</a></p>
</div>
<script>{DL}
var img=null,cv=document.getElementById('cv'),ctx=cv.getContext('2d');
var ox=0,oy=0,dragging=false,lastX=0,lastY=0;
file.onchange=function(){{if(file.files[0])loadImg(file.files[0],function(i){{img=i;ox=0;oy=0;draw();}});}};
['zoom','br','ct'].forEach(function(id){{document.getElementById(id).oninput=draw;}});
function setSize(){{var p=psize.value.split(',');cv.width=+p[0];cv.height=+p[1];draw();}}
function draw(){{var W=cv.width,H=cv.height;
ctx.fillStyle='#ffffff';ctx.fillRect(0,0,W,H);
if(!img){{ctx.fillStyle='#f4f9ff';ctx.fillRect(0,0,W,H);
ctx.fillStyle='#5b6b82';ctx.font='bold '+Math.round(W/14)+'px sans-serif';ctx.textAlign='center';
ctx.fillText('📸 Photo yahan dikhegi',W/2,H/2-10);
ctx.font=Math.round(W/19)+'px sans-serif';
ctx.fillText('Upar se photo chunein',W/2,H/2+34);return;}}
var strip=(pname.value||pdate.value)?Math.round(H*0.13):0;
ctx.save();ctx.beginPath();ctx.rect(0,0,W,H-strip);ctx.clip();
ctx.filter='brightness('+br.value+'%) contrast('+ct.value+'%)';
var z=zoom.value/100,scale=Math.max(W/img.width,(H-strip)/img.height)*z;
var w=img.width*scale,h=img.height*scale;
ctx.drawImage(img,(W-w)/2+ox,((H-strip)-h)/2+oy,w,h);
ctx.restore();ctx.filter='none';
if(strip){{ctx.fillStyle='#fff';ctx.fillRect(0,H-strip,W,strip);
ctx.fillStyle='#111';ctx.textAlign='center';
ctx.font='bold '+Math.round(strip*0.42)+'px sans-serif';
ctx.fillText(pname.value,W/2,H-strip+strip*0.48);
ctx.font=Math.round(strip*0.36)+'px sans-serif';
ctx.fillText(pdate.value,W/2,H-strip+strip*0.9);}}}}
cv.addEventListener('pointerdown',function(e){{dragging=true;lastX=e.clientX;lastY=e.clientY;
cv.setPointerCapture(e.pointerId);}});
cv.addEventListener('pointermove',function(e){{if(!dragging||!img)return;
var r=cv.getBoundingClientRect(),k=cv.width/r.width;
ox+=(e.clientX-lastX)*k;oy+=(e.clientY-lastY)*k;
lastX=e.clientX;lastY=e.clientY;draw();}});
cv.addEventListener('pointerup',function(){{dragging=false;}});
function sheetCanvas(){{var n=+copies.value;
var is46=document.getElementById('paper').value=='4x6';
var pw=cv.width,ph=cv.height;
var cols=is46?Math.max(1,Math.floor(1800/(pw+24))):(n<=4?2:(n<=6?3:4));
var rows=Math.ceil(n/cols);
var c=document.createElement('canvas');
c.width=is46?1800:2480;c.height=is46?1200:3508;
if(is46&&rows*(ph+24)>1200){{c.width=1200;c.height=1800;
cols=Math.max(1,Math.floor(1200/(pw+24)));rows=Math.ceil(n/cols);}}
var x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);
var gap=24,totalW=cols*pw+(cols-1)*gap;
var sx=Math.round((c.width-totalW)/2),sy=40,k=0;
for(var r=0;r<rows;r++)for(var col=0;col<cols&&k<n;col++,k++){{
x.drawImage(cv,sx+col*(pw+gap),sy+r*(ph+gap));
x.strokeStyle='#bbb';x.strokeRect(sx+col*(pw+gap),sy+r*(ph+gap),pw,ph);}}
return c;}}
function needImg(){{if(!img){{alert('Pehle photo chunein.');return false;}}return true;}}
function dlSingle(){{if(needImg())downloadURL(cv.toDataURL('image/jpeg',0.95),'passport-photo.jpg');}}
function dlSheet(){{if(needImg())downloadURL(sheetCanvas().toDataURL('image/jpeg',0.95),'passport-sheet.jpg');}}
function printSheet(){{if(!needImg())return;var is46=document.getElementById('paper').value=='4x6';
var w=window.open('');
w.document.write('<html><head><title>Passport Sheet</title><style>@page{{size:'
+(is46?'4in 6in':'A4')+';margin:0}}body{{margin:0}}img{{width:100%;display:block}}</style></head>'
+'<body><img src="'+sheetCanvas().toDataURL('image/png')+'"></body></html>');
w.document.close();w.focus();setTimeout(function(){{w.print();}},500);}}
draw();
</script>""")

# ---------- Photo Resize KB ----------
PAGES["photo-resize-kb.html"] = page("Photo / Signature Resize (KB me)",
 "Exam form ke liye photo ya signature ko exact pixel size aur KB limit ke andar karein.",
 f"""<div class="toolbox">
<label>Photo / Signature chunein<input type="file" id="file" accept="image/*,.heic,.heif"></label>
<label>Preset<select id="preset" onchange="applyPreset()">
<option value="200,230,50">Exam Photo — 200×230 px, 50 KB tak</option>
<option value="140,60,20">Signature — 140×60 px, 20 KB tak</option>
<option value="413,531,100">Passport Photo — 413×531 px, 100 KB tak</option>
<option value="600,600,100">Square Photo — 600×600 px, 100 KB tak</option>
<option value="0,0,0">Apna size khud bharein</option></select></label>
<div class="row3"><div><label>Width (px)<input type="number" id="w" value="200"></label></div>
<div><label>Height (px)<input type="number" id="h" value="230"></label></div>
<div><label>Max Size (KB)<input type="number" id="kb" value="50"></label></div></div>
<p><button class="btn" onclick="process()">Resize Karein</button></p>
<div class="out" id="out" style="display:none"></div>
<p><img id="prev" style="max-width:260px;border:1px solid var(--line);border-radius:12px"></p>
<button class="btn blue" id="dl" style="display:none">Download Karein</button>
</div>
<script>{DL}
var img=null,resultURL='';
file.onchange=function(){{if(file.files[0])loadImg(file.files[0],function(i){{img=i;out.style.display='block';out.textContent='Original: '+i.width+'×'+i.height+' px, '+(file.files[0].size/1024).toFixed(1)+' KB';}});}};
function applyPreset(){{var p=preset.value.split(',').map(Number);if(p[0]){{w.value=p[0];h.value=p[1];kb.value=p[2];}}}}
function process(){{if(!img){{alert('Pehle photo chunein');return;}}
var W=+w.value,H=+h.value,target=+kb.value*1024;
var c=document.createElement('canvas');c.width=W;c.height=H;var x=c.getContext('2d');
x.fillStyle='#fff';x.fillRect(0,0,W,H);
var scale=Math.max(W/img.width,H/img.height),dw=img.width*scale,dh=img.height*scale;
x.drawImage(img,(W-dw)/2,(H-dh)/2,dw,dh);
var q=0.95,url=c.toDataURL('image/jpeg',q);
while(url.length*0.75>target&&q>0.1){{q-=0.05;url=c.toDataURL('image/jpeg',q);}}
resultURL=url;prev.src=url;dl.style.display='inline-block';
out.style.display='block';out.textContent='Taiyaar: '+W+'×'+H+' px, lagbhag '+Math.round(url.length*0.75/1024)+' KB';}}
dl.onclick=function(){{downloadURL(resultURL,'resized-photo.jpg');}};
</script>""")

# ---------- Image Merge ----------
PAGES["image-merge.html"] = page("Photo Merge / Join",
 "Kai photo ko ek hi photo me jodein — Aadhaar front-back, document pages ya photo collage ke liye.",
 f"""<div class="toolbox">
<label>Photos chunein (2 ya zyada)<input type="file" id="files" accept="image/*,.heic,.heif" multiple></label>
<div class="row3"><div><label>Direction<select id="dir"><option value="v">Upar–Neeche</option><option value="h">Side-by-Side</option><option value="g">Grid</option></select></label></div>
<div><label>Gap (px)<input type="number" id="gap" value="20"></label></div>
<div><label>Background<select id="bg"><option value="#ffffff">Safed</option><option value="#000000">Kala</option></select></label></div></div>
<p><button class="btn" onclick="merge()">Merge Karein</button>
<button class="btn blue" id="dl" style="display:none">Download Karein</button></p>
<canvas id="cv" class="preview"></canvas>
</div>
<script>{DL}
var imgs=[];
files.onchange=function(){{imgs=[];var list=[...files.files];var done=0;
list.forEach(function(f,i){{loadImg(f,function(im){{imgs[i]=im;if(++done==list.length)merge();}});}});}};
function merge(){{if(imgs.length<2){{alert('Kam se kam 2 photo chunein');return;}}
var g=+gap.value,cv=document.getElementById('cv'),x=cv.getContext('2d');
var maxW=1400,scaled=imgs.map(function(im){{var s=Math.min(1,maxW/im.width);return{{im:im,w:Math.round(im.width*s),h:Math.round(im.height*s)}};}});
if(dir.value=='v'){{cv.width=Math.max(...scaled.map(s=>s.w));cv.height=scaled.reduce((a,s)=>a+s.h,0)+g*(scaled.length-1);}}
else if(dir.value=='h'){{var mh=Math.max(...scaled.map(s=>s.h));scaled.forEach(s=>{{s.w=Math.round(s.w*mh/s.h);s.h=mh;}});
cv.width=scaled.reduce((a,s)=>a+s.w,0)+g*(scaled.length-1);cv.height=mh;}}
else{{var cols=2,cellW=Math.max(...scaled.map(s=>s.w)),rows=Math.ceil(scaled.length/cols);
scaled.forEach(s=>{{s.h=Math.round(s.h*cellW/s.w);s.w=cellW;}});
cv.width=cellW*cols+g;cv.height=rows*(Math.max(...scaled.map(s=>s.h)))+g*(rows-1);}}
x.fillStyle=bg.value;x.fillRect(0,0,cv.width,cv.height);
var px=0,py=0,cellH=Math.max(...scaled.map(s=>s.h));
scaled.forEach(function(s,i){{if(dir.value=='v'){{x.drawImage(s.im,(cv.width-s.w)/2,py,s.w,s.h);py+=s.h+g;}}
else if(dir.value=='h'){{x.drawImage(s.im,px,0,s.w,s.h);px+=s.w+g;}}
else{{x.drawImage(s.im,(i%2)*(s.w+g),Math.floor(i/2)*(cellH+g),s.w,s.h);}}}});
dl.style.display='inline-block';}}
dl.onclick=function(){{downloadURL(document.getElementById('cv').toDataURL('image/jpeg',0.92),'merged-photo.jpg');}};
</script>""")

# ---------- Image Convert / Edit ----------
PAGES["image-convert.html"] = page("Photo Convert / Edit",
 "Photo ka format badlein (JPG/PNG/WebP), ghumayein, black-white karein aur scan saaf karein.",
 f"""<div class="toolbox">
<label>Photo chunein<input type="file" id="file" accept="image/*,.heic,.heif"></label>
<div class="row3"><div><label>Format<select id="fmt"><option value="image/jpeg">JPG</option><option value="image/png">PNG</option><option value="image/webp">WebP</option></select></label></div>
<div><label>Rotate<select id="rot"><option value="0">0°</option><option value="90">90°</option><option value="180">180°</option><option value="270">270°</option></select></label></div>
<div><label>Effect<select id="fx"><option value="">Normal</option><option value="grayscale(1)">Black & White</option><option value="grayscale(1) contrast(1.4)">Scan Saaf (B/W + Contrast)</option><option value="sepia(0.6)">Sepia</option></select></label></div></div>
<div class="row"><div><label>Brightness<input type="range" id="br" min="50" max="150" value="100"></label></div>
<div><label>Contrast<input type="range" id="ct" min="50" max="150" value="100"></label></div></div>
<p><canvas id="cv" class="preview"></canvas></p>
<button class="btn" onclick="dlFile()">Download Karein</button>
</div>
<script>{DL}
var img=null;
file.onchange=function(){{if(file.files[0])loadImg(file.files[0],function(i){{img=i;draw();}});}};
['rot','fx','br','ct'].forEach(function(id){{document.getElementById(id).oninput=draw;}});
function draw(){{if(!img)return;var cv=document.getElementById('cv'),x=cv.getContext('2d'),r=+rot.value;
var swap=(r==90||r==270);cv.width=swap?img.height:img.width;cv.height=swap?img.width:img.height;
x.fillStyle='#fff';x.fillRect(0,0,cv.width,cv.height);
x.filter=(fx.value+' brightness('+br.value+'%) contrast('+ct.value+'%)').trim();
x.save();x.translate(cv.width/2,cv.height/2);x.rotate(r*Math.PI/180);
x.drawImage(img,-img.width/2,-img.height/2);x.restore();x.filter='none';}}
function dlFile(){{var ext=fmt.value.split('/')[1];downloadURL(document.getElementById('cv').toDataURL(fmt.value,0.92),'photo.'+ext);}}
</script>""")

# ---------- Image to PDF ----------
PAGES["image-to-pdf.html"] = page("Photo se PDF",
 "Kai photo ya scan ko ek PDF file me badlein — form upload aur print ke liye.",
 f"""<div class="toolbox">
<label>Photos chunein<input type="file" id="files" accept="image/*,.heic,.heif" multiple></label>
<label>Ek page par photo<select id="per"><option value="1">1 photo (poora A4)</option><option value="2">2 photo</option><option value="4">4 photo</option></select></label>
<p><button class="btn" onclick="makePDF()">PDF Banayein</button></p>
<div class="out" id="out" style="display:none"></div>
</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
<script>{DL}
async function makePDF(){{var list=[...files.files];if(!list.length){{alert('Pehle photo chunein');return;}}
out.style.display='block';out.textContent='PDF ban raha hai…';
var doc=new jspdf.jsPDF('p','mm','a4'),perPage=+per.value,imgs=[];
for(var f of list){{imgs.push(await new Promise(function(res){{loadImg(f,res);}}));}}
var slots={{1:[[10,10,190,277]],2:[[10,10,190,135],[10,152,190,135]],
4:[[10,10,92,135],[108,10,92,135],[10,152,92,135],[108,152,92,135]]}}[perPage];
imgs.forEach(function(im,i){{var s=slots[i%perPage];if(i>0&&i%perPage==0)doc.addPage();
var c=document.createElement('canvas');c.width=im.width;c.height=im.height;
c.getContext('2d').drawImage(im,0,0);
var ratio=Math.min(s[2]/im.width,s[3]/im.height),w=im.width*ratio,h=im.height*ratio;
doc.addImage(c.toDataURL('image/jpeg',0.9),'JPEG',s[0]+(s[2]-w)/2,s[1]+(s[3]-h)/2,w,h);}});
doc.save('tasknest-photos.pdf');out.textContent='PDF taiyaar hai — '+imgs.length+' photo, download ho gaya.';}}
</script>""")

# ---------- PDF Tools ----------
PAGES["pdf-tools.html"] = page("PDF Merge / Split / Rotate",
 "Kai PDF ko ek karein, PDF se kuch page alag karein, ya saare page ghumayein.",
 f"""<div class="toolbox">
<h3>1. PDF Merge (jodein)</h3>
<label>PDF files chunein (2 ya zyada)<input type="file" id="mfiles" accept="application/pdf" multiple></label>
<p><button class="btn" onclick="mergePDF()">Merge karke Download</button></p>
<hr><h3>2. PDF Split (page alag karein)</h3>
<label>PDF chunein<input type="file" id="sfile" accept="application/pdf"></label>
<label>Page number (jaise 1-3 ya 2,5,7)<input id="pages" placeholder="1-3"></label>
<p><button class="btn blue" onclick="splitPDF()">Alag karke Download</button></p>
<hr><h3>3. PDF Rotate (ghumayein)</h3>
<label>PDF chunein<input type="file" id="rfile" accept="application/pdf"></label>
<label>Angle<select id="angle"><option>90</option><option>180</option><option>270</option></select></label>
<p><button class="btn orange" onclick="rotatePDF()">Rotate karke Download</button></p>
<div class="out" id="out" style="display:none"></div>
</div>
<script src="https://unpkg.com/pdf-lib@1.17.1/dist/pdf-lib.min.js"></script>
<script>{DL}
function saveBytes(bytes,name){{downloadURL(URL.createObjectURL(new Blob([bytes],{{type:'application/pdf'}})),name);}}
function msg(t){{out.style.display='block';out.textContent=t;}}
async function mergePDF(){{var list=[...mfiles.files];if(list.length<2){{alert('Kam se kam 2 PDF chunein');return;}}
msg('Merge ho raha hai…');var outDoc=await PDFLib.PDFDocument.create();
for(var f of list){{var doc=await PDFLib.PDFDocument.load(await f.arrayBuffer());
var copied=await outDoc.copyPages(doc,doc.getPageIndices());copied.forEach(p=>outDoc.addPage(p));}}
saveBytes(await outDoc.save(),'merged.pdf');msg('Merge ho gaya — download ho gaya.');}}
async function splitPDF(){{if(!sfile.files[0]){{alert('PDF chunein');return;}}
var doc=await PDFLib.PDFDocument.load(await sfile.files[0].arrayBuffer()),total=doc.getPageCount(),idx=[];
pages.value.split(',').forEach(function(part){{part=part.trim();
if(part.includes('-')){{var a=part.split('-').map(Number);for(var i=a[0];i<=a[1];i++)idx.push(i-1);}}
else if(part)idx.push(+part-1);}});
idx=idx.filter(i=>i>=0&&i<total);if(!idx.length){{alert('Sahi page number likhein. Kul page: '+total);return;}}
var outDoc=await PDFLib.PDFDocument.create();
var copied=await outDoc.copyPages(doc,idx);copied.forEach(p=>outDoc.addPage(p));
saveBytes(await outDoc.save(),'split-pages.pdf');msg(idx.length+' page alag ho gaye — download ho gaya.');}}
async function rotatePDF(){{if(!rfile.files[0]){{alert('PDF chunein');return;}}
var doc=await PDFLib.PDFDocument.load(await rfile.files[0].arrayBuffer());
doc.getPages().forEach(function(p){{p.setRotation(PDFLib.degrees((p.getRotation().angle+ +angle.value)%360));}});
saveBytes(await doc.save(),'rotated.pdf');msg('Rotate ho gaya — download ho gaya.');}}
</script>""")

# ---------- PDF to Image ----------
PAGES["pdf-to-image.html"] = page("PDF se Photo (JPG)",
 "PDF ke har page ko JPG photo me badlein — WhatsApp par bhejne ya form me lagane ke liye.",
 f"""<div class="toolbox">
<label>PDF chunein<input type="file" id="file" accept="application/pdf"></label>
<div class="out" id="out" style="display:none"></div>
<div id="thumbs" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:14px;margin-top:16px"></div>
</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>
<script>{DL}
pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
file.onchange=async function(){{if(!file.files[0])return;
out.style.display='block';out.textContent='PDF khul raha hai…';thumbs.innerHTML='';
var pdf=await pdfjsLib.getDocument({{data:await file.files[0].arrayBuffer()}}).promise;
out.textContent='Kul '+pdf.numPages+' page hain. Har page ke neeche Download button hai.';
for(var n=1;n<=pdf.numPages;n++){{var pg=await pdf.getPage(n),vp=pg.getViewport({{scale:2}});
var c=document.createElement('canvas');c.width=vp.width;c.height=vp.height;
await pg.render({{canvasContext:c.getContext('2d'),viewport:vp}}).promise;
var div=document.createElement('div');
div.innerHTML='<img src="'+c.toDataURL('image/jpeg',0.9)+'" style="width:100%;border:1px solid var(--line);border-radius:10px">';
var b=document.createElement('button');b.className='btn blue';b.textContent='Page '+n+' Download';
(function(url,num){{b.onclick=function(){{downloadURL(url,'page-'+num+'.jpg');}};}})(c.toDataURL('image/jpeg',0.92),n);
div.appendChild(b);thumbs.appendChild(div);}}}};
</script>""")

# ---------- ID Card Print ----------
PAGES["id-card-print.html"] = page("Aadhaar / PAN Card Print",
 "Card ki photo daalein — card apne aap crop hokar A4 page par asli PVC size (85.6×54 mm) me print layout banega. Table par rakhe card ki photo bhi chalegi.",
 f"""<div class="toolbox noprint">
<div class="row"><div><label>Card ka FRONT photo<input type="file" id="front" accept="image/*,.heic,.heif"></label></div>
<div><label>Card ka BACK photo<input type="file" id="back" accept="image/*,.heic,.heif"></label></div></div>
<div class="row"><div><label>Auto Crop (card apne aap katega)<select id="autocrop" onchange="redrawAll()">
<option value="yes" selected>Haan — card crop karke lagayein</option>
<option value="no">Nahi — poori photo lagayein</option></select></label></div>
<div><label>Kinara (margin)<input type="range" id="margin" min="-20" max="50" value="6" oninput="redrawAll()"></label></div></div>
<label>Layout<select id="layout"><option value="pvc">PVC size (85.6×54 mm) — lamination ke liye</option>
<option value="big">Bada size (A4 par aadha-aadha)</option></select></label>
<p><button class="btn" onclick="draw()">Layout Banayein</button>
<button class="btn orange" onclick="printLayout()">🖨️ Print Karein (sirf card)</button>
<button class="btn blue" onclick="dlSheet()">Photo Download</button></p>
</div>
<p style="text-align:center"><canvas id="cv" class="preview" width="1240" height="1754" style="width:min(620px,100%)"></canvas></p>
<script>{DL}
var fImg=null,bImg=null,fRaw=null,bRaw=null;
front.onchange=function(){{if(front.files[0])loadImg(front.files[0],function(i){{fRaw=i;redrawAll();}});}};
back.onchange=function(){{if(back.files[0])loadImg(back.files[0],function(i){{bRaw=i;redrawAll();}});}};
layout.onchange=draw;
function autoCrop(img){{
return deskewCrop(img,+document.getElementById('margin').value);}}
function redrawAll(){{
var auto=document.getElementById('autocrop').value=='yes';
fImg=fRaw?(auto?autoCrop(fRaw):fRaw):null;
bImg=bRaw?(auto?autoCrop(bRaw):bRaw):null;draw();}}
function draw(){{var cv=document.getElementById('cv'),x=cv.getContext('2d');
x.fillStyle='#fff';x.fillRect(0,0,1240,1754);
var w,h,y1,y2;
if(layout.value=='pvc'){{w=1011;h=638;y1=180;y2=900;}}else{{w=1120;h=706;y1=90;y2=880;}}
var px=(1240-w)/2;
[[fImg,y1,'FRONT'],[bImg,y2,'BACK']].forEach(function(pair){{
x.strokeStyle='#999';x.setLineDash([8,6]);x.strokeRect(px,pair[1],w,h);x.setLineDash([]);
if(pair[0])x.drawImage(pair[0],px,pair[1],w,h);
else{{x.fillStyle='#888';x.font='42px sans-serif';x.textAlign='center';x.fillText(pair[2]+' photo yahan aayegi',620,pair[1]+h/2);}}}});}}
function dlSheet(){{downloadURL(document.getElementById('cv').toDataURL('image/jpeg',0.95),'card-print.jpg');}}
function printLayout(){{var w=window.open('');
w.document.write('<html><head><title>Card Print</title><style>@page{{size:A4;margin:0}}'
+'body{{margin:0}}img{{width:210mm;height:297mm;display:block}}</style></head><body>'
+'<img src="'+document.getElementById('cv').toDataURL('image/png')+'"></body></html>');
w.document.close();w.focus();setTimeout(function(){{w.print();}},500);}}
draw();
</script>""")

# ---------- QR Generator ----------
PAGES["qr-generator.html"] = page("QR Code Generator",
 "UPI payment, website, WhatsApp number ya kisi bhi text ka QR code banayein aur print karein.",
 f"""<div class="toolbox">
<label>QR me kya hoga?<select id="kind" onchange="hint()">
<option value="upi">UPI Payment</option><option value="wa">WhatsApp Number</option>
<option value="url">Website Link</option><option value="text">Koi Text</option></select></label>
<label id="lbl">UPI ID (jaise naam@okhdfcbank)<input id="val" placeholder="naam@upi"></label>
<label>Naam (UPI ke liye, optional)<input id="pname" placeholder="Dukaan ka naam"></label>
<p><button class="btn" onclick="make()">QR Banayein</button>
<button class="btn blue" id="dl" style="display:none">Download Karein</button>
<button class="btn orange" id="pr" style="display:none" onclick="window.print()">Print Karein</button></p>
<div id="qr" style="text-align:center;padding:16px"></div>
</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>
<script>{DL}
function hint(){{lbl.firstChild.textContent={{upi:'UPI ID (jaise naam@okhdfcbank)',wa:'WhatsApp number (10 digit)',url:'Website link',text:'Text likhein'}}[kind.value];}}
function make(){{var v=val.value.trim();if(!v){{alert('Pehle detail bharein');return;}}
var data=v;
if(kind.value=='upi')data='upi://pay?pa='+encodeURIComponent(v)+(pname.value?'&pn='+encodeURIComponent(pname.value):'')+'&cu=INR';
if(kind.value=='wa')data='https://wa.me/91'+v.replace(/\\D/g,'').slice(-10);
qr.innerHTML='';new QRCode(qr,{{text:data,width:320,height:320}});
dl.style.display='inline-block';pr.style.display='inline-block';}}
dl.onclick=function(){{var img=qr.querySelector('img'),c=qr.querySelector('canvas');
downloadURL(img?img.src:c.toDataURL(),'qr-code.png');}};
</script>""")

# ---------- Calculator ----------
PAGES["calculator.html"] = page("Age / EMI / GST / Percentage Calculator",
 "Form ke liye sahi umar, loan EMI, GST aur percentage — sab ganana ek jagah.",
 f"""<div class="toolbox"><h3>Umar (Age) Calculator</h3>
<div class="row"><div><label>Janm tithi (din/mahina/saal)<input type="date" id="dob" lang="hi-IN"></label></div>
<div><label>Kis date tak<input type="date" id="till"></label></div></div>
<p><button class="btn" onclick="age()">Umar Nikalein</button></p><div class="out" id="ageOut" style="display:none"></div>
<hr><h3>Loan EMI Calculator</h3>
<div class="row3"><div><label>Loan rakam (₹)<input type="number" id="amt" value="100000"></label></div>
<div><label>Byaj dar (% saal)<input type="number" id="rate" value="12" step="0.1"></label></div>
<div><label>Samay (mahine)<input type="number" id="months" value="24"></label></div></div>
<p><button class="btn blue" onclick="emi()">EMI Nikalein</button></p><div class="out" id="emiOut" style="display:none"></div>
<hr><h3>GST Calculator</h3>
<div class="row3"><div><label>Rakam (₹)<input type="number" id="gamt" value="1000"></label></div>
<div><label>GST %<input type="number" id="gpct" value="18"></label></div>
<div><label>Tarika<select id="gtype"><option value="add">GST jodein</option><option value="remove">GST hatayein (kul rakam se)</option></select></label></div></div>
<p><button class="btn orange" onclick="gst()">GST Nikalein</button></p><div class="out" id="gstOut" style="display:none"></div>
<hr><h3>Percentage Calculator</h3>
<div class="row"><div><label>Kul ank / rakam<input type="number" id="ptotal" value="500"></label></div>
<div><label>Mile ank / rakam<input type="number" id="pgot" value="350"></label></div></div>
<p><button class="btn" onclick="pct()">Percentage Nikalein</button></p><div class="out" id="pctOut" style="display:none"></div>
</div>
<script>
till.value=new Date().toISOString().slice(0,10);
function age(){{if(!dob.value){{alert('Janm tithi chunein');return;}}
var d=new Date(dob.value),t=new Date(till.value),y=t.getFullYear()-d.getFullYear(),m=t.getMonth()-d.getMonth(),day=t.getDate()-d.getDate();
if(day<0){{m--;day+=new Date(t.getFullYear(),t.getMonth(),0).getDate();}}
if(m<0){{y--;m+=12;}}
ageOut.style.display='block';ageOut.textContent='Umar: '+y+' saal, '+m+' mahine, '+day+' din';}}
function emi(){{var P=+amt.value,r=+rate.value/1200,n=+months.value;
var e=P*r*Math.pow(1+r,n)/(Math.pow(1+r,n)-1);
emiOut.style.display='block';
emiOut.innerHTML='Mahine ki EMI: ₹'+Math.round(e).toLocaleString('en-IN')+'<br>Kul bhugtan: ₹'+Math.round(e*n).toLocaleString('en-IN')+'<br>Kul byaj: ₹'+Math.round(e*n-P).toLocaleString('en-IN');}}
function pct(){{var t=+ptotal.value,g=+pgot.value;
pctOut.style.display='block';
pctOut.textContent=t?('Percentage: '+(g/t*100).toFixed(2)+'%'):'Kul ank sahi bharein.';}}
function gst(){{var a=+gamt.value,p=+gpct.value,base,tax,total;
if(gtype.value=='add'){{base=a;tax=a*p/100;total=a+tax;}}
else{{total=a;base=a*100/(100+p);tax=total-base;}}
gstOut.style.display='block';
gstOut.innerHTML='Asli rakam: ₹'+base.toFixed(2)+'<br>GST: ₹'+tax.toFixed(2)+'<br>Kul: ₹'+total.toFixed(2);}}
</script>""", badge="")

# ---------- Letter Generator ----------
PAGES["letter-generator.html"] = page("Application / Letter Generator",
 "School chhutti, bank, ration card aadi ke liye Hindi application taiyaar karke print karein.",
 f"""<div class="toolbox noprint">
<label>Application kis ke liye?<select id="tpl" onchange="fill()">
<option value="school">School me chhutti ke liye</option>
<option value="bank">Bank me account / passbook ke liye</option>
<option value="ration">Ration card me naam jodne ke liye</option>
<option value="panchayat">Gram Panchayat / Mukhiya ko</option>
<option value="custom">Apna khud likhein</option></select></label>
<div class="row"><div><label>Aapka naam<input id="lname" placeholder="Poora naam" oninput="fill()"></label></div>
<div><label>Gaon / Shahar, Jila<input id="lplace" placeholder="Jaise Rampur, Patna" oninput="fill()"></label></div></div>
<label>Mobile number<input id="lmobile" placeholder="10 digit" oninput="fill()"></label>
<p><button class="btn orange" onclick="window.print()">Print Karein</button></p>
</div>
<div class="info" id="letter" style="white-space:pre-wrap;font-size:17px;max-width:800px;margin:22px auto"></div>
<script>
var T={{
school:{{to:'Seva me,\\nShri Maan Pradhanadhyapak Mahoday,\\n[School ka naam]',sub:'Vishay: Chhutti ke liye aavedan',body:'Mahoday,\\nSavinay nivedan hai ki main aapke vidyalaya ka chhatra hoon. Ghar par zaruri kaam hone ke karan main kuch din vidyalaya nahi aa sakunga.\\nAtah aapse nivedan hai ki kripya mujhe chhutti pradan karne ki kripa karein. Main aapka sada aabhari rahunga.'}},
bank:{{to:'Seva me,\\nShri Maan Shakha Prabandhak Mahoday,\\n[Bank ka naam]',sub:'Vishay: Bank khata / passbook sambandhit aavedan',body:'Mahoday,\\nSavinay nivedan hai ki mera khata aapki shakha me hai. Mujhe apne khate ke sambandh me sahayata chahiye. Kripya mera kaam karne ki kripa karein.\\nMain aapka aabhari rahunga.'}},
ration:{{to:'Seva me,\\nShri Maan Prakhand Aapurti Padadhikari Mahoday',sub:'Vishay: Ration card me naam jodne ke liye aavedan',body:'Mahoday,\\nSavinay nivedan hai ki hamare parivar ke ration card me naye sadasya ka naam jodna hai. Sabhi zaruri kagaj is aavedan ke saath lage hain.\\nAtah aapse nivedan hai ki kripya naam jodne ki kripa karein.'}},
panchayat:{{to:'Seva me,\\nShri Maan Mukhiya Ji,\\nGram Panchayat',sub:'Vishay: Aavedan patra',body:'Mahoday,\\nSavinay nivedan hai ki main aapke panchayat ka nivasi hoon. Meri samasya par dhyan dekar samadhan karne ki kripa karein.\\nMain aapka aabhari rahunga.'}},
custom:{{to:'Seva me,\\n[Naam / Pad]',sub:'Vishay: ',body:'Mahoday,\\nSavinay nivedan hai ki…'}}}};
function fill(){{var t=T[tpl.value],today=new Date().toLocaleDateString('hi-IN');
letter.textContent=t.to+'\\n\\n'+t.sub+'\\n\\n'+t.body+'\\n\\nDhanyavaad.\\n\\nAapka vishwaspaatra,\\n'+(lname.value||'[Aapka naam]')+'\\n'+(lplace.value||'[Gaon, Jila]')+'\\nMobile: '+(lmobile.value||'')+'\\nDinank: '+today;}}
fill();
</script>""")

# ---------- Resume Maker ----------
PAGES["resume-maker.html"] = page("Resume / Biodata Maker",
 "Customer ki jankari bharkar saaf-suthra resume banayein aur print karein.",
 f"""<div class="toolbox noprint">
<div class="row"><div><label>Poora naam<input id="rname" oninput="draw()"></label></div>
<div><label>Kaam / Post (jaise Data Entry Operator)<input id="rpost" oninput="draw()"></label></div></div>
<div class="row"><div><label>Mobile<input id="rmobile" oninput="draw()"></label></div>
<div><label>Email<input id="remail" oninput="draw()"></label></div></div>
<label>Pata<input id="raddr" oninput="draw()"></label>
<label>Padhai (har line me ek — jaise: 12th, Bihar Board, 2022)<textarea id="redu" rows="3" oninput="draw()"></textarea></label>
<label>Anubhav / Kaam (har line me ek)<textarea id="rexp" rows="3" oninput="draw()"></textarea></label>
<label>Skills (comma se alag — jaise: Excel, Typing, Internet)<input id="rskill" oninput="draw()"></label>
<p><button class="btn orange" onclick="window.print()">Resume Print Karein</button></p>
</div>
<div class="info" id="resume" style="max-width:800px;margin:22px auto"></div>
<script>
function lines(t){{return t.split('\\n').filter(Boolean).map(function(l){{return '<li>'+l+'</li>';}}).join('');}}
function draw(){{resume.innerHTML='<h2 style="text-align:center;margin:0">'+(rname.value||'Aapka Naam')+'</h2>'
+'<p style="text-align:center;color:var(--mut)">'+(rpost.value||'')+'<br>'+(rmobile.value||'')+(remail.value?' | '+remail.value:'')+'<br>'+(raddr.value||'')+'</p><hr>'
+(redu.value?'<h3>Padhai (Education)</h3><ul>'+lines(redu.value)+'</ul>':'')
+(rexp.value?'<h3>Anubhav (Experience)</h3><ul>'+lines(rexp.value)+'</ul>':'')
+(rskill.value?'<h3>Skills</h3><p>'+rskill.value+'</p>':'')
+'<p style="margin-top:36px">Dinank: '+new Date().toLocaleDateString('hi-IN')+'<span style="float:right">Hastakshar</span></p>';}}
draw();
</script>""")

# ---------- Govt Links ----------
LINKS = [
 ("Aadhaar (UIDAI)","https://uidai.gov.in","Download, PVC card, status"),
 ("PAN Card (Income Tax)","https://www.incometax.gov.in","Naya PAN, correction"),
 ("Voter ID (ECI)","https://voters.eci.gov.in","Naya voter card, correction"),
 ("Ayushman Bharat (PM-JAY)","https://beneficiary.nha.gov.in","Ayushman card, eligibility"),
 ("Bihar RTPS","https://serviceonline.bihar.gov.in","Jati, niwas, aay praman patra"),
 ("IGNOU","https://www.ignou.ac.in","Admission, re-registration, exam form"),
 ("SSC","https://ssc.gov.in","SSC exam form aur result"),
 ("Railway (IRCTC)","https://www.irctc.co.in","Train ticket booking"),
 ("PM-Kisan","https://pmkisan.gov.in","Kisan samman nidhi status"),
 ("E-Shram","https://eshram.gov.in","E-Shram card registration"),
 ("DigiLocker","https://www.digilocker.gov.in","Digital document locker"),
 ("Parivahan (DL/RC)","https://parivahan.gov.in","Driving licence, gaadi RC"),
 ("Passport Seva","https://www.passportindia.gov.in","Passport aavedan"),
 ("Bihar Scholarship (PMS)","https://pmsonline.bih.nic.in","Bihar scholarship form"),
 ("EPFO (PF)","https://www.epfindia.gov.in","PF balance aur claim"),
 ("Ration Card Bihar","https://epds.bihar.gov.in","Ration card list aur status"),
 ("ABHA Health ID","https://abha.abdm.gov.in","ABHA card banana"),
 ("UMANG","https://web.umang.gov.in","Kai sarkari seva ek jagah"),
]
link_cards = "".join(
 f'<div class="tcard" data-text="{(n+" "+d).lower()}"><a class="card" href="{u}" target="_blank" rel="noopener"><div class="icon">🏛️</div><h3>{n}</h3><p>{d}</p><p style="color:var(--blue);font-weight:800">Official site kholein ↗</p></a></div>'
 for n,u,d in LINKS)
PAGES["govt-links.html"] = page("Sarkari Portal Links — Sabhi Official Site Ek Jagah",
 "PAN, Voter, Ayushman, RTPS, IGNOU, SSC aadi sabhi sarkari portal ke official link ek hi page par.",
 f"""<div class="search" style="margin:0 0 22px;box-shadow:0 8px 24px #0b4f9c14"><input id="q" placeholder="Portal search karein… jaise pan, voter, ignou" oninput="filterCards()"></div>
<div class="grid">{link_cards}</div>
<div class="warn" style="margin-top:24px">⚠️ Ye sabhi link official sarkari website ke hain aur naye tab me khulenge. Kisi bhi site par OTP/password customer se lekar khud na bharein — customer ko khud OTP dalne dein.</div>
<script>
function filterCards(){{var q=document.getElementById('q').value.toLowerCase();
document.querySelectorAll('.tcard').forEach(function(d){{d.style.display=d.dataset.text.includes(q)?'':'none';}});}}
</script>""")

def build():
    PAGES["tools.html"] = hub()
    here = os.path.dirname(os.path.abspath(__file__))
    for name, content in PAGES.items():
        with open(os.path.join(here, name), "w", encoding="utf-8") as fh:
            fh.write(content)
    # sitemap me tool pages jodein
    sm_path=os.path.join(here,"sitemap.xml")
    if os.path.exists(sm_path):
        sm=open(sm_path,encoding="utf-8").read()
        add="".join(f"<url><loc>https://www.tasknest.me/{n}</loc></url>\n" for n in sorted(PAGES) if n not in sm)
        open(sm_path,"w",encoding="utf-8").write(sm.replace("</urlset>",add+"</urlset>"))
    print(f"{len(PAGES)} tool pages generated")
    return sorted(PAGES)

if __name__ == "__main__":
    for f in build(): print(f)
