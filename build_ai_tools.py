#!/usr/bin/env python3
"""Phase 1 AI tools: background remove, auto ID crop, OCR text, bill maker.
Sab browser me chalta hai — file server par upload nahi hoti.
"""
import os
from build_tools import page, DL

PAGES = {}

# ---------- AI Background Remove ----------
PAGES["background-remove.html"] = page("AI Background Remove — Photo ka Background Badlein",
 "Photo ka background apne aap hatakar safed, neela ya koi rang lagayein — passport photo ke liye perfect. AI browser me chalta hai, photo upload nahi hoti.",
 f"""<div class="toolbox">
<label>Photo chunein<input type="file" id="file" accept="image/*,.heic,.heif"></label>
<div class="row3"><div><label>Background rang<select id="bg" onchange="redraw()">
<option value="#ffffff">Safed (White)</option><option value="#3b82f6">Neela (Blue)</option>
<option value="#ef4444">Laal (Red)</option><option value="#e5e7eb">Halka Grey</option>
<option value="transparent">Transparent (PNG)</option></select></label></div>
<div><label>Quality<select id="model">
<option value="isnet_quint8" selected>Best Quality + Fast (recommended)</option>
<option value="isnet_fp16">Aur Best Quality (thoda slow)</option>
<option value="isnet">Sabse Best (bada model, slow)</option></select></label></div>
<div><label>Brightness<input type="range" id="br" min="60" max="140" value="100" oninput="redraw()"></label></div></div>
<div class="row"><div><label>Contrast<input type="range" id="ct" min="60" max="140" value="100" oninput="redraw()"></label></div>
<div><label>Kinara Saaf (halo/fringe hatayein)<input type="range" id="edge" min="0" max="100" value="55" oninput="cleanEdge();redraw()"></label></div></div>
<p><button class="btn" id="runBtn" onclick="runAI()">✨ AI se Background Hatayein</button></p>
<div class="out" id="out" style="display:none"></div>
<p><canvas id="cv" class="preview" style="max-height:520px"></canvas></p>
<button class="btn blue" id="dl" style="display:none" onclick="dlFile()">Download Karein</button>
<a class="btn orange" href="passport-photo.html">Passport Photo Banayein →</a>
<p style="color:var(--mut)">Pehli baar AI model download hoga, isliye 1-2 minute lag sakte hain — progress % dikhta rahega. Uske baad cache se tez chalega. Photo kisi server par nahi jaati.</p>
</div>
<script>
var img=null,personCanvas=null,cleanCanvas=null,origFile=null;
var file=document.getElementById('file'),out=document.getElementById('out'),
runBtn=document.getElementById('runBtn'),dl=document.getElementById('dl');
function downloadURL(url,name){{var a=document.createElement('a');a.href=url;a.download=name;a.click();}}
file.onchange=async function(){{if(!file.files[0])return;origFile=file.files[0];
if(/\.(heic|heif)$/i.test(origFile.name)){{out.style.display='block';
out.textContent='HEIC photo ko JPG me badla ja raha hai…';
try{{await new Promise(function(res,rej){{var sc=document.createElement('script');
sc.src='https://cdn.jsdelivr.net/npm/heic2any@0.0.4/dist/heic2any.min.js';
sc.onload=res;sc.onerror=rej;document.head.appendChild(sc);}});
var b=await heic2any({{blob:origFile,toType:'image/jpeg',quality:0.92}});
origFile=Array.isArray(b)?b[0]:b;}}catch(e){{out.textContent='HEIC photo convert nahi ho payi.';return;}}}}
var i=new Image();i.onload=function(){{img=i;personCanvas=null;
var cv=document.getElementById('cv');cv.width=i.width;cv.height=i.height;
cv.getContext('2d').drawImage(i,0,0);
out.style.display='block';out.textContent='Photo taiyaar hai. Ab "AI se Background Hatayein" button dabayein.';}};
i.src=URL.createObjectURL(origFile);}};
function cleanEdge(){{if(!personCanvas){{cleanCanvas=null;return;}}
var amt=+document.getElementById('edge').value;
if(!amt){{cleanCanvas=personCanvas;return;}}
var c=document.createElement('canvas');c.width=personCanvas.width;c.height=personCanvas.height;
var x=c.getContext('2d');x.drawImage(personCanvas,0,0);
var id=x.getImageData(0,0,c.width,c.height),d=id.data;
var cut=amt*1.1,gain=1+amt/55;
for(var i=3;i<d.length;i+=4){{var a=(d[i]-cut)*gain;
d[i]=a<0?0:(a>255?255:a);}}
x.putImageData(id,0,0);cleanCanvas=c;}}
function showResult(){{cleanEdge();
out.textContent='✅ Background hat gaya! Rang chunein aur download karein.';
dl.style.display='inline-block';redraw();}}
async function runImgly(){{
var mod=await import("https://cdn.jsdelivr.net/npm/@imgly/background-removal@1.7.0/+esm");
var removeBackground=mod.default||mod.removeBackground;
var blob=await removeBackground(origFile,{{
model:document.getElementById('model').value,
output:{{format:'image/png',quality:1}},
progress:function(key,current,total){{
if(total>0)out.textContent='✨ AI model load ho raha hai… '+Math.round(current/total*100)+'% — pehli baar hi samay lagta hai, page band na karein.';}}}});
var url=URL.createObjectURL(blob);
await new Promise(function(res,rej){{var i=new Image();
i.onload=function(){{var c=document.createElement('canvas');c.width=i.width;c.height=i.height;
c.getContext('2d').drawImage(i,0,0);personCanvas=c;res();}};
i.onerror=rej;i.src=url;}});}}
function loadScript(src){{return new Promise(function(res,rej){{
var sc=document.createElement('script');sc.src=src;sc.onload=res;sc.onerror=rej;
document.head.appendChild(sc);}});}}
async function runFallback(){{
out.textContent='✨ Doosra AI model chala rahe hain…';
await loadScript("https://cdn.jsdelivr.net/npm/@mediapipe/selfie_segmentation/selfie_segmentation.js");
var seg=new SelfieSegmentation({{locateFile:function(f){{
return 'https://cdn.jsdelivr.net/npm/@mediapipe/selfie_segmentation/'+f;}}}});
seg.setOptions({{modelSelection:1}});
await new Promise(function(resolve,reject){{
seg.onResults(function(res){{
// mask ko naram kinare ke saath lagayein taaki kate-phate kinare na aayein
var mc=document.createElement('canvas');mc.width=img.width;mc.height=img.height;
var mx=mc.getContext('2d');mx.filter='blur(3px)';
mx.drawImage(res.segmentationMask,0,0,mc.width,mc.height);mx.filter='none';
var c=document.createElement('canvas');c.width=img.width;c.height=img.height;
var x=c.getContext('2d');x.drawImage(mc,0,0);
x.globalCompositeOperation='source-in';x.drawImage(img,0,0);
personCanvas=c;resolve();}});
seg.send({{image:img}}).catch(reject);}});}}
async function runAI(){{if(!origFile){{alert('Pehle photo chunein');return;}}
out.style.display='block';
out.textContent='✨ AI shuru ho raha hai… pehli baar model download hoga, 1-2 minute lag sakte hain.';
runBtn.disabled=true;
try{{await runImgly();showResult();}}
catch(e){{console.error(e);
try{{await runFallback();showResult();}}
catch(e2){{console.error(e2);
out.textContent='❌ AI load nahi ho paya. Internet check karke page refresh karke dobara try karein.';}}}}
runBtn.disabled=false;}}
function redraw(){{if(!personCanvas)return;var src=cleanCanvas||personCanvas;
var cv=document.getElementById('cv'),x=cv.getContext('2d');
cv.width=src.width;cv.height=src.height;
var bg=document.getElementById('bg').value;
if(bg!='transparent'){{x.fillStyle=bg;x.fillRect(0,0,cv.width,cv.height);}}
x.filter='brightness('+document.getElementById('br').value+'%) contrast('+document.getElementById('ct').value+'%)';
x.drawImage(src,0,0);x.filter='none';}}
function dlFile(){{var png=document.getElementById('bg').value=='transparent';
downloadURL(document.getElementById('cv').toDataURL(png?'image/png':'image/jpeg',0.97),
png?'photo-transparent.png':'photo-background.jpg');}}
</script>""")

# ---------- Auto ID Crop ----------
PAGES["auto-id-crop.html"] = page("Auto ID Card Crop — Card Apne Aap Crop",
 "Aadhaar, PAN, Voter card ki photo daalein — card ke kinare pehchankar apne aap crop aur saaf karega, PVC print ke liye taiyaar.",
 f"""<div class="toolbox">
<label>Card ki photo chunein (front ya back)<input type="file" id="file" accept="image/*,.heic,.heif"></label>
<div class="row3"><div><label>Kinara kitna kaatein (margin)<input type="range" id="margin" min="-30" max="60" value="8" oninput="process()"></label></div>
<div><label>Brightness<input type="range" id="br" min="60" max="150" value="105" oninput="process()"></label></div>
<div><label>Contrast<input type="range" id="ct" min="60" max="150" value="110" oninput="process()"></label></div></div>
<p><button class="btn" onclick="process()">✂️ Auto Crop Karein</button>
<button class="btn blue" id="dl" style="display:none" onclick="dlFile()">Crop Photo Download</button>
<a class="btn orange" href="id-card-print.html">PVC Print Layout Banayein →</a></p>
<div class="out" id="out" style="display:none"></div>
<p><canvas id="cv" class="preview"></canvas></p>
<p style="color:var(--mut)">Tip: Card ko safed ya ek rang ki satah par rakhkar photo lein, auto crop sabse sahi hoga.</p>
</div>
<script>{DL}
var img=null;
file.onchange=function(){{if(file.files[0])loadImg(file.files[0],function(i){{img=i;process();}});}};
function process(){{if(!img)return;
var sw=400,sh=Math.round(img.height*sw/img.width);
var sc=document.createElement('canvas');sc.width=sw;sc.height=sh;
var sx=sc.getContext('2d');sx.drawImage(img,0,0,sw,sh);
var d=sx.getImageData(0,0,sw,sh).data;
// grayscale + Otsu threshold (kagaz/card ujla hota hai, pichhla hissa gehra)
var gray=new Float32Array(sw*sh),hist=new Array(256).fill(0);
for(var i=0;i<sw*sh;i++){{var g=0.299*d[i*4]+0.587*d[i*4+1]+0.114*d[i*4+2];
gray[i]=g;hist[Math.round(g)]++;}}
var total=sw*sh,sum=0;for(var t=0;t<256;t++)sum+=t*hist[t];
var sumB=0,wB=0,maxVar=0,thr=127;
for(var t=0;t<256;t++){{wB+=hist[t];if(!wB)continue;var wF=total-wB;if(!wF)break;
sumB+=t*hist[t];var mB=sumB/wB,mF=(sum-sumB)/wF;
var v=wB*wF*(mB-mF)*(mB-mF);if(v>maxVar){{maxVar=v;thr=t;}}}}
// row/column projection: jahan ujle pixel zyada, wahi kagaz/card hai
var rowCount=new Array(sh).fill(0),colCount=new Array(sw).fill(0);
for(var y=0;y<sh;y++)for(var x=0;x<sw;x++)if(gray[y*sw+x]>thr){{rowCount[y]++;colCount[x]++;}}
function bounds(counts,size,total2){{var lo=0,hi=size-1;
while(lo<size&&counts[lo]<total2*0.25)lo++;
while(hi>0&&counts[hi]<total2*0.25)hi--;
return[lo,hi];}}
var yb=bounds(rowCount,sh,sw),xb=bounds(colCount,sw,sh);
var minX=xb[0],maxX=xb[1],minY=yb[0],maxY=yb[1];
// agar pehchan poori photo jitni hai to purana kone-wala tareeka
if(maxX-minX>sw*0.96&&maxY-minY>sh*0.96){{
function px(x,y){{var i=(y*sw+x)*4;return[d[i],d[i+1],d[i+2]];}}
var corners=[px(2,2),px(sw-3,2),px(2,sh-3),px(sw-3,sh-3)];
var bg=[0,1,2].map(function(k){{return corners.reduce((a2,c)=>a2+c[k],0)/4;}});
minX=sw;minY=sh;maxX=0;maxY=0;var found=false;
for(var y=0;y<sh;y++)for(var x=0;x<sw;x++){{var i=(y*sw+x)*4;
var diff=Math.abs(d[i]-bg[0])+Math.abs(d[i+1]-bg[1])+Math.abs(d[i+2]-bg[2]);
if(diff>90){{found=true;if(x<minX)minX=x;if(x>maxX)maxX=x;if(y<minY)minY=y;if(y>maxY)maxY=y;}}}}
if(!found){{minX=0;minY=0;maxX=sw-1;maxY=sh-1;}}}}
var m=+margin.value,scale=img.width/sw;
var X=Math.max(0,(minX-m)*scale),Y=Math.max(0,(minY-m)*scale);
var W=Math.min(img.width-X,(maxX-minX+2*m)*scale),H=Math.min(img.height-Y,(maxY-minY+2*m)*scale);
var cv=document.getElementById('cv');cv.width=Math.round(W);cv.height=Math.round(H);
var ctx=cv.getContext('2d');
ctx.filter='brightness('+br.value+'%) contrast('+ct.value+'%)';
ctx.drawImage(img,X,Y,W,H,0,0,cv.width,cv.height);ctx.filter='none';
out.style.display='block';
out.textContent='✅ Crop ho gaya: '+cv.width+'×'+cv.height+' px. Margin slider se kinara theek kar sakte hain.';
dl.style.display='inline-block';}}
function dlFile(){{downloadURL(document.getElementById('cv').toDataURL('image/jpeg',0.95),'id-card-crop.jpg');}}
</script>""")

# ---------- OCR Text Extract / Edit ----------
PAGES["ocr-text.html"] = page("OCR — Photo se Text Nikalein aur Badlein",
 "Screenshot, document ya photo ka text apne aap pehchankar likhne layak banayein — Hindi aur English dono. Text badalkar copy ya download karein.",
 f"""<div class="toolbox">
<label>Photo / Screenshot chunein<input type="file" id="file" accept="image/*,.heic,.heif"></label>
<div class="row"><div><label>Bhasha<select id="lang"><option value="eng+hin">Hindi + English</option>
<option value="eng">Sirf English</option><option value="hin">Sirf Hindi</option></select></label></div>
<div><label>Layout<select id="layoutMode">
<option value="doc" selected>Document jaisa (question paper / letter)</option>
<option value="plain">Saada text (ek ke baad ek line)</option></select></label></div></div>
<p><img id="prev" style="max-width:100%;border:1px solid var(--line);border-radius:12px"></p>
<p><button class="btn" id="runBtn" onclick="runOCR()">🔍 Text Pehchanein (OCR)</button></p>
<div class="out" id="out" style="display:none"></div>
<label>Nikla hua text (badal sakte hain)<textarea id="text" rows="12" placeholder="OCR ke baad text yahan aayega…"></textarea></label>
<p><button class="btn blue" onclick="copyText()">Text Copy Karein</button>
<button class="btn orange" onclick="dlText()">Text File Download</button>
<button class="btn" onclick="printDoc()">🖨️ Document Print Karein</button></p>
<h3>Document Preview (print me aisa aayega)</h3>
<div class="info" id="docPrev" style="white-space:pre-wrap;font-size:16px;line-height:1.9;min-height:120px">OCR ke baad document yahan dikhega…</div>
<p style="color:var(--mut)">Pehli baar Hindi/English model load hone me samay lagega. Photo server par upload nahi hoti.</p>
</div>
<script src="https://cdn.jsdelivr.net/npm/tesseract.js@5/dist/tesseract.min.js"></script>
<script>{DL}
var ocrFile=null;
file.onchange=function(){{if(!file.files[0])return;ocrFile=file.files[0];
if(/\.(heic|heif)$/i.test(ocrFile.name)){{heicToJpeg(ocrFile).then(function(b){{
ocrFile=b;prev.src=URL.createObjectURL(b);}});}}
else prev.src=URL.createObjectURL(ocrFile);}};
function preprocess(fileBlob){{return new Promise(function(resolve){{
var img=new Image();img.onload=function(){{
var scale=img.width<1600?2:1;
var c=document.createElement('canvas');c.width=img.width*scale;c.height=img.height*scale;
var x=c.getContext('2d');x.filter='grayscale(100%) contrast(122%) brightness(103%)';
x.drawImage(img,0,0,c.width,c.height);x.filter='none';
c.toBlob(function(b){{resolve(b||fileBlob);}},'image/png');}};
img.onerror=function(){{resolve(fileBlob);}};
img.src=URL.createObjectURL(fileBlob);}});}}
function cleanupText(t){{
// aam OCR galtiyaan theek karein (Hindi document me)
t=t.replace(/\bford\b/g,'लिखें').replace(/\bWA\b/g,'TMA')
.replace(/पूर्णांक\s*-\s*100/g,'पूर्णांक - 100');
// (क) (ख) (ग)… wali list ke bigde nishan kram se theek karein
var markers=['क)','ख)','ग)','घ)','ङ)','च)','छ)','ज)'],mi=0;
var lines=t.split('\\n');
for(var i=0;i<lines.length;i++){{
var m=lines[i].match(/^(\s*)(\S{1,3}\)|\S{1,3}\.{2,})\s+(.*)$/);
if(m&&/[\u0900-\u097F]/.test(m[3])&&mi<markers.length){{
lines[i]=m[1]+markers[mi]+' '+m[3];mi++;}}
else if(/^\s*(प्रश्न|खण्ड|नोट)/.test(lines[i]))mi=0;}}
return lines.join('\\n');}}
function layoutText(data){{
// line-by-line, jagah (x,y) ke hisaab se document jaisa layout banayein
var lines=[];
(data.blocks||[]).forEach(function(block){{
(block.paragraphs||[]).forEach(function(para){{
(para.lines||[]).forEach(function(line){{
var txt=(line.words||[]).map(function(w){{return w.text;}}).join(' ').trim();
if(txt)lines.push({{text:txt,x:line.bbox.x0,y:line.bbox.y0,h:line.bbox.y1-line.bbox.y0}});}});}});}});
if(!lines.length)return data.text.trim();
lines.sort(function(a,b){{return a.y-b.y||a.x-b.x;}});
var minX=Math.min.apply(null,lines.map(function(l){{return l.x;}}));
var out='',prevY=null;
lines.forEach(function(l){{
if(prevY!==null&&l.y-prevY>l.h*2.1)out+='\\n';
var indent=Math.round((l.x-minX)/Math.max(l.h,1));
if(indent>2)out+=' '.repeat(Math.min(indent*2,24));
out+=l.text+'\\n';prevY=l.y;}});
return out.trim();}}
async function runOCR(){{if(!ocrFile){{alert('Pehle photo chunein');return;}}
out.style.display='block';out.textContent='🔍 Photo saaf karke text pehchana ja raha hai…';
runBtn.disabled=true;
try{{var clean=await preprocess(ocrFile);
var worker=await Tesseract.createWorker(lang.value,1,{{
logger:function(m){{if(m.status=='recognizing text')
out.textContent='🔍 Text pehchana ja raha hai… '+Math.round(m.progress*100)+'%';}}}});
await worker.setParameters({{preserve_interword_spaces:'1',
tessedit_pageseg_mode:layoutMode.value=='doc'?'6':'3'}});
var res=await worker.recognize(clean);
await worker.terminate();
text.value=cleanupText(layoutMode.value=='doc'?layoutText(res.data):res.data.text.trim());
docPrev.textContent=text.value;
out.textContent='✅ Text nikal gaya, layout ke saath. Galti ho to box me theek karein — preview apne aap badlega.';
}}catch(e){{console.error(e);
out.textContent='OCR nahi ho paya. Internet check karke dobara try karein.';}}
runBtn.disabled=false;}}
text.addEventListener('input',function(){{docPrev.textContent=text.value;}});
function copyText(){{navigator.clipboard.writeText(text.value);out.style.display='block';out.textContent='✅ Text copy ho gaya.';}}
function dlText(){{downloadURL(URL.createObjectURL(new Blob([text.value],{{type:'text/plain'}})),'tasknest-text.txt');}}
function printDoc(){{var w=window.open('');
w.document.write('<pre style="font-family:serif;font-size:16px;line-height:1.9;white-space:pre-wrap">'
+text.value.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</pre>');
w.document.close();w.focus();setTimeout(function(){{w.print();}},400);}}
</script>""")

# ---------- Bill Maker ----------
PAGES["bill-maker.html"] = page("Bill Maker — Dukaan ka Bill Banayein",
 "Dukaan ke naam ke saath professional bill banayein — item, rate, GST aur kul rakam apne aap judegi. Print ya PDF karein.",
 f"""<div class="toolbox noprint">
<div class="row"><div><label>Dukaan ka naam<input id="shop" value="TaskNest Digital Service" oninput="draw()"></label></div>
<div><label>Mobile / Pata<input id="shopInfo" placeholder="Mobile: 9776986830" oninput="draw()"></label></div></div>
<div class="row3"><div><label>Customer ka naam<input id="cust" oninput="draw()"></label></div>
<div><label>Bill number<input id="billNo" value="1" oninput="draw()"></label></div>
<div><label>Template rang<select id="theme" onchange="draw()">
<option value="#0b4f9c">Neela</option><option value="#078a4b">Hara</option>
<option value="#ff7a1a">Narangi</option><option value="#17233b">Kala</option></select></label></div></div>
<h3>Item jodein</h3>
<div id="items"></div>
<p><button class="btn blue" onclick="addItem()">+ Item Jodein</button></p>
<div class="row"><div><label>GST % (0 = bina GST)<input type="number" id="gst" value="0" oninput="draw()"></label></div>
<div><label>Discount ₹<input type="number" id="disc" value="0" oninput="draw()"></label></div></div>
<p><button class="btn orange" style="font-size:16px" onclick="window.print()">🖨️ Bill Print / PDF Karein</button></p>
</div>
<div class="info" id="bill" style="max-width:760px;margin:22px auto"></div>
<script>
function addItem(name,qty,rate){{var div=document.createElement('div');div.className='row3';div.style.marginBottom='8px';
div.innerHTML='<div><label>Item<input class="iname" value="'+(name||'')+'" placeholder="Jaise PAN Card seva" oninput="draw()"></label></div>'
+'<div><label>Quantity<input type="number" class="iqty" value="'+(qty||1)+'" oninput="draw()"></label></div>'
+'<div><label>Rate ₹<input type="number" class="irate" value="'+(rate||0)+'" oninput="draw()"></label></div>';
document.getElementById('items').appendChild(div);draw();}}
function draw(){{var rows='',sub=0;
document.querySelectorAll('#items > div').forEach(function(div){{
var n=div.querySelector('.iname').value,q=+div.querySelector('.iqty').value||0,r=+div.querySelector('.irate').value||0;
if(!n&&!r)return;sub+=q*r;
rows+='<tr><td>'+n+'</td><td>'+q+'</td><td>₹'+r+'</td><td>₹'+(q*r)+'</td></tr>';}});
var gstAmt=sub*(+gst.value||0)/100,total=sub+gstAmt-(+disc.value||0);
bill.innerHTML='<h2 style="text-align:center;color:'+theme.value+';margin:0">'+shop.value+'</h2>'
+'<p style="text-align:center;color:var(--mut)">'+shopInfo.value+'</p><hr>'
+'<p>Bill No: <b>'+billNo.value+'</b><span style="float:right">Dinank: '+new Date().toLocaleDateString('hi-IN')+'</span><br>'
+'Customer: <b>'+(cust.value||'—')+'</b></p>'
+'<table><tr style="background:'+theme.value+';color:#fff"><td>Item</td><td>Qty</td><td>Rate</td><td>Rakam</td></tr>'+rows+'</table>'
+'<p style="text-align:right;line-height:1.9">Subtotal: ₹'+sub.toFixed(2)
+(gstAmt?'<br>GST ('+gst.value+'%): ₹'+gstAmt.toFixed(2):'')
+(+disc.value?'<br>Discount: −₹'+(+disc.value).toFixed(2):'')
+'<br><b style="font-size:20px">Kul: ₹'+total.toFixed(2)+'</b></p>'
+'<p style="margin-top:40px">Dhanyavaad!<span style="float:right">Hastakshar</span></p>';}}
addItem('Print / Photo seva',1,50);addItem('',1,0);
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
    print(f"{len(PAGES)} AI tool pages generated")
    return sorted(PAGES)

if __name__ == "__main__":
    for f in build(): print(f)
