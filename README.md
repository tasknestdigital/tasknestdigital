# TaskNest Digital Service — All-in-One CSC Website

Multi-page website: sabhi CSC / online seva ek jagah.
PAN, Voter ID, Ayushman, ABHA, Ration Card, Jati–Niwas–Aay, EWS/OBC,
Scholarship, Exam Form, IGNOU, Ticket, Bill Payment, Excel aadi —
har service ka alag page (documents, price, process, FAQ, WhatsApp order form).

## Pages (46 HTML pages)
- `index.html` — Home (search + category filter)
- `services.html` — Sabhi services
- `category-*.html` — Category pages (Documents, Certificates, Yojana, Education, Health, Banking & Bill, Business, Travel, Print)
- Har service ka page, jaise `pan-card.html`, `ayushman-card.html`, `ignou-support.html`
- `partner.html` — Cyber cafe partner, `guides.html` + guide pages
- `about.html`, `contact.html`, `privacy.html`, `disclaimer.html`
- `style.css`, `sitemap.xml`, `robots.txt`

## Badlav kaise karein
Saare pages `build_site.py` se bante hain. Usme `CONFIG` (naam, WhatsApp, email)
ya `SERVICES` (service, price, documents) badalkar chalaye:
```
python3 build_site.py
```
Phir files GitHub par push karein.

## Live (GitHub Pages)
Repo → Settings → Pages → Deploy from a branch → `main` / `/ (root)` → Save.
Custom domain (tasknest.me) Pages settings se jodein aur DNS me GitHub Pages
ke record lagayein.

## Dhyan dein
- Private assistance service hai, sarkari website nahi — disclaimer har page par hai
- Customer se OTP/password kabhi na mangein
- Banking/money-transfer jaisi regulated seva sirf authorized point se karein
