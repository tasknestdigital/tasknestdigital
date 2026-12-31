#!/usr/bin/env python3
"""TaskNest QR Print system pages: qr-print.html, print-upload.html, shop-dashboard.html"""
import os
from build_tools import page, DL

PAGES = {}

# ---------- Landing + Shop QR Poster Generator ----------
PAGES["qr-print.html"] = page("TaskNest QR Print — QR Scan Karke Print",
 "Customer dukaan ka QR scan kare, phone se file bheje, payment kare aur print apne aap nikle — bina WhatsApp, bina pen drive.",
 f"""<div class="warn" style="margin-bottom:20px">🚧 <b>Ye system abhi demo mode me hai.</b> Customer ke phone se dukaan tak file pahunchane wala hissa (backend) judna baki hai. Abhi aap QR poster banakar aur demo page dekhkar samajh sakte hain ki system kaise chalega.</div>
<div class="steps">
<div class="step"><div class="num">1</div><h3>Customer QR scan kare</h3><p>Dukaan counter par laga QR phone camera se scan kare. Koi app nahi chahiye.</p></div>
<div class="step"><div class="num">2</div><h3>File bheje aur payment kare</h3><p>PDF/photo upload kare, Black-White ya Colour, page aur copy chune, UPI ya counter par payment kare.</p></div>
<div class="step"><div class="num">3</div><h3>Print apne aap nikle</h3><p>Job seedha dukaan ke dashboard par aayega. Print Agent judne par printer apne aap print karega aur file delete ho jayegi.</p></div>
</div>

<div class="toolbox" style="margin-top:26px">
<h2>Apni dukaan ka QR Poster banayein</h2>
<p class="sub">Detail bharein, QR poster taiyaar ho jayega. Print karke counter par lagayein.</p>
<div class="row"><div><label>Dukaan ka naam<input id="shop" value="TaskNest"></label></div>
<div><label>UPI ID (payment ke liye)<input id="upi" placeholder="naam@upi"></label></div></div>
<div class="row3"><div><label>Black-White print (₹/page)<input type="number" id="bw" value="5"></label></div>
<div><label>Colour print (₹/page)<input type="number" id="color" value="10"></label></div>
<div><label>Photo print (₹)<input type="number" id="photo" value="30"></label></div></div>
<p><button class="btn" onclick="makePoster()">QR Poster Banayein</button>
<button class="btn orange" id="pr" style="display:none" onclick="window.print()">Poster Print Karein</button></p>
<div id="poster" style="text-align:center;border:3px dashed var(--blue);border-radius:20px;padding:28px;display:none"></div>
</div>

<div class="info" style="margin-top:26px">
<h2>System kaise kaam karega?</h2>
<p><b>Customer page:</b> QR scan karne par <b>print-upload</b> page khulta hai — file, print setting aur payment wahi hota hai.</p>
<p><b>Dukaan dashboard:</b> <a href="shop-dashboard.html" style="color:var(--blue);font-weight:800">Shop Dashboard</a> par saare print job dikhte hain — print karein, done mark karein.</p>
<p><b>Auto-print:</b> Dukaan ke Windows PC par chhota sa <b>Print Agent</b> chalega jo job aate hi printer se print nikaal dega aur file delete kar dega. Agent ki file website ke GitHub repo me <b>print-agent</b> folder me hai.</p>
<p><b>Cloud jodna:</b> Customer ke phone se dukaan ke PC tak file pahunchane ke liye free Firebase backend judna hai. Wo judte hi ye poora system live kaam karega — abhi demo mode me ek hi device par test ho sakta hai.</p>
<p><a class="btn blue" href="print-upload.html?shop=TaskNest&bw=5&color=10&photo=30">Customer Page Demo Dekhein</a>
<a class="btn" href="shop-dashboard.html">Shop Dashboard Dekhein</a></p>
</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>
<script>
function makePoster(){{var base=location.origin+location.pathname.replace(/[^/]*$/,'');
var link=base+'print-upload.html?shop='+encodeURIComponent(shop.value)
+'&upi='+encodeURIComponent(upi.value)+'&bw='+bw.value+'&color='+color.value+'&photo='+photo.value;
poster.style.display='block';
poster.innerHTML='<h2 style="color:var(--blue)">'+shop.value+'</h2><p style="font-size:19px;font-weight:800">📷 QR Scan Karke Print Nikalein</p>'
+'<div id="qrbox" style="display:flex;justify-content:center;padding:10px"></div>'
+'<p>Black-White ₹'+bw.value+'/page • Colour ₹'+color.value+'/page • Photo ₹'+photo.value+'</p>'
+'<p style="color:var(--mut)">Phone se file bhejein, payment karein, print yahi milega.<br>WhatsApp / Pen Drive ki zarurat nahi.</p>';
new QRCode(document.getElementById('qrbox'),{{text:link,width:300,height:300}});
pr.style.display='inline-block';}}
</script>""", badge="🚧 Demo mode — backend judna baki hai")

# ---------- Customer Upload Page ----------
PAGES["print-upload.html"] = page("Print Ke Liye File Bhejein",
 "Apni PDF ya photo chunein, print setting select karein aur payment karke print nikalein.",
 f"""<div class="toolbox">
<h2 id="shopName">TaskNest</h2>
<label>Apna naam<input id="cname" placeholder="Naam likhein"></label>
<label>Mobile number<input id="cmobile" inputmode="tel" placeholder="10 digit mobile"></label>
<label>Print ke liye file chunein (PDF / Photo)<input type="file" id="file" accept="application/pdf,image/*"></label>
<div class="out" id="fileInfo" style="display:none"></div>
<div class="row3"><div><label>Print type<select id="ptype" onchange="calc()">
<option value="bw">Black & White</option><option value="color">Colour</option><option value="photo">Photo Print</option></select></label></div>
<div><label>Copy (kitni baar)<input type="number" id="copies" value="1" min="1" onchange="calc()"></label></div>
<div><label>Page (PDF ke liye, khali = sab)<input id="prange" placeholder="Jaise 1-3" onchange="calc()"></label></div></div>
<div class="out" id="priceOut">File chunte hi kul rakam dikhegi.</div>
<label>Payment kaise karenge?<select id="pay" onchange="calc()">
<option value="counter">Counter par payment</option><option value="upi">UPI se abhi payment</option></select></label>
<div id="upiBox" style="text-align:center;display:none;padding:14px"></div>
<p><button class="btn" style="font-size:17px;padding:15px;width:100%" onclick="submitJob()">Print Ke Liye Bhejein →</button></p>
<div class="out" id="done" style="display:none"></div>
</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>
<script>
var Q=new URLSearchParams(location.search);
var SHOP=Q.get('shop')||'TaskNest',UPI=Q.get('upi')||'';
var RATE={{bw:+(Q.get('bw')||5),color:+(Q.get('color')||10),photo:+(Q.get('photo')||30)}};
shopName.textContent=SHOP+' — Print Seva';
pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
var totalPages=1,fileData='';
file.onchange=async function(){{var f=file.files[0];if(!f)return;
fileInfo.style.display='block';
if(f.type=='application/pdf'){{var pdf=await pdfjsLib.getDocument({{data:await f.arrayBuffer()}}).promise;
totalPages=pdf.numPages;fileInfo.textContent='📄 '+f.name+' — '+totalPages+' page';}}
else{{totalPages=1;fileInfo.textContent='🖼️ '+f.name;}}
var reader=new FileReader();reader.onload=function(){{fileData=reader.result;}};reader.readAsDataURL(f);
calc();}};
function pageCount(){{var r=prange.value.trim();if(!r)return totalPages;var n=0;
r.split(',').forEach(function(p){{p=p.trim();if(p.includes('-')){{var a=p.split('-').map(Number);n+=Math.max(0,a[1]-a[0]+1);}}else if(p)n++;}});
return Math.min(n,totalPages)||totalPages;}}
function amount(){{var per=ptype.value=='photo'?RATE.photo:RATE[ptype.value]*pageCount();
return per*(+copies.value||1);}}
function calc(){{var a=amount();
priceOut.innerHTML='Kul rakam: <b style="font-size:22px">₹'+a+'</b> ('+pageCount()+' page × '+(+copies.value||1)+' copy)';
if(pay.value=='upi'&&UPI){{upiBox.style.display='block';upiBox.innerHTML='<p><b>UPI app se scan karke ₹'+a+' bhejein</b></p><div id="uq" style="display:flex;justify-content:center"></div>';
new QRCode(document.getElementById('uq'),{{text:'upi://pay?pa='+encodeURIComponent(UPI)+'&pn='+encodeURIComponent(SHOP)+'&am='+a+'&cu=INR',width:240,height:240}});}}
else if(pay.value=='upi'){{upiBox.style.display='block';upiBox.innerHTML='<p>Dukaan ki UPI ID set nahi hai — counter par payment karein.</p>';}}
else upiBox.style.display='none';}}
function submitJob(){{if(!file.files[0]){{alert('Pehle file chunein');return;}}
if(!cname.value.trim()){{alert('Apna naam likhein');return;}}
var token='TN'+Math.floor(1000+Math.random()*9000);
var job={{token:token,shop:SHOP,name:cname.value,mobile:cmobile.value,fileName:file.files[0].name,
type:ptype.value,pages:pageCount(),copies:+copies.value,amount:amount(),
pay:pay.value,status:'pending',time:new Date().toLocaleString('hi-IN'),data:fileData}};
try{{var jobs=JSON.parse(localStorage.getItem('tasknestJobs')||'[]');jobs.unshift(job);
localStorage.setItem('tasknestJobs',JSON.stringify(jobs));}}catch(e){{}}
done.style.display='block';
done.innerHTML='✅ <b>Print job bhej diya gaya!</b><br>Aapka token number: <b style="font-size:24px">'+token+'</b><br>'
+'Counter par ye token batayein. Kul rakam: ₹'+job.amount+(pay.value=='counter'?' (counter par dein)':' (UPI se bheja)');
window.scrollTo(0,document.body.scrollHeight);}}
calc();
</script>""")

# ---------- Shop Dashboard ----------
PAGES["shop-dashboard.html"] = page("Shop Dashboard — Print Job",
 "Customer ke bheje hue print job dekhein, print karein aur done mark karein.",
 f"""<div class="toolbox">
<div class="row"><div><button class="btn" onclick="render()">🔄 Job Refresh Karein</button></div>
<div><button class="btn orange" onclick="clearDone()">Done Job Saaf Karein</button></div></div>
<div class="out" id="summary"></div>
<div id="jobs" style="margin-top:16px"></div>
<p style="color:var(--mut)">Demo mode: abhi job isi browser me dikhte hain. Firebase cloud judne ke baad customer ke phone se bheja job seedha yahan aayega aur Print Agent apne aap print karega.</p>
</div>
<script>{DL}
function getJobs(){{try{{return JSON.parse(localStorage.getItem('tasknestJobs')||'[]');}}catch(e){{return[];}}}}
function setJobs(j){{localStorage.setItem('tasknestJobs',JSON.stringify(j));}}
function render(){{var jobs=getJobs(),pend=jobs.filter(j=>j.status=='pending');
var earn=jobs.filter(j=>j.status=='done').reduce((a,j)=>a+j.amount,0);
summary.innerHTML='Pending job: <b>'+pend.length+'</b> • Kul job: <b>'+jobs.length+'</b> • Done se kamai: <b>₹'+earn+'</b>';
jobsEl=document.getElementById('jobs');
if(!jobs.length){{jobsEl.innerHTML='<p>Abhi koi print job nahi aaya hai. Customer ko dukaan ka QR scan karwayein.</p>';return;}}
jobsEl.innerHTML=jobs.map(function(j,i){{
return '<div class="info" style="margin-bottom:12px"><b style="font-size:19px">'+j.token+'</b> — '+j.name
+(j.mobile?' ('+j.mobile+')':'')+'<br>📄 '+j.fileName+'<br>'
+(j.type=='bw'?'Black & White':j.type=='color'?'Colour':'Photo')+' • '+j.pages+' page • '+j.copies+' copy • <b>₹'+j.amount+'</b>'
+' • '+(j.pay=='upi'?'UPI payment':'Counter payment')+'<br><small>'+j.time+'</small><br>'
+'<span class="badge" style="background:'+(j.status=='done'?'#d9f5e5':'#fff4e5')+';color:var(--ink)">'+(j.status=='done'?'✅ Print ho gaya':'⏳ Pending')+'</span> '
+(j.data?'<button class="btn blue" onclick="printJob('+i+')">Print Karein</button> ':'')
+(j.status=='pending'?'<button class="btn" onclick="markDone('+i+')">Done Mark Karein</button>':'')
+'</div>';}}).join('');}}
function printJob(i){{var j=getJobs()[i];if(!j||!j.data)return;
if(j.data.startsWith('data:application/pdf')){{var w=window.open('');w.document.write('<iframe src="'+j.data+'" style="width:100%;height:100vh;border:0"></iframe>');w.document.close();}}
else{{var w=window.open('');w.document.write('<img src="'+j.data+'" style="width:100%">');w.document.close();w.focus();setTimeout(function(){{w.print();}},500);}}}}
function markDone(i){{var jobs=getJobs();jobs[i].status='done';jobs[i].data='';setJobs(jobs);render();}}
function clearDone(){{setJobs(getJobs().filter(j=>j.status!='done'));render();}}
render();setInterval(render,15000);
</script>""")

def build():
    here = os.path.dirname(os.path.abspath(__file__))
    for name, content in PAGES.items():
        with open(os.path.join(here, name), "w", encoding="utf-8") as fh:
            fh.write(content)
    sm_path = os.path.join(here, "sitemap.xml")
    if os.path.exists(sm_path):
        sm = open(sm_path, encoding="utf-8").read()
        add = "".join(f"<url><loc>https://www.tasknest.me/{n}</loc></url>\n" for n in sorted(PAGES) if n not in sm)
        open(sm_path, "w", encoding="utf-8").write(sm.replace("</urlset>", add + "</urlset>"))
    print(f"{len(PAGES)} QR print pages generated")
    return sorted(PAGES)

if __name__ == "__main__":
    for f in build(): print(f)
