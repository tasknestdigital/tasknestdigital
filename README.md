# TaskNest Digital Service — All-in-One CSC Website

Ek hi website par sabhi CSC / online seva: PAN, Voter ID, Ayushman, Ration Card,
Jati–Niwas–Aay, Scholarship, Exam Form, IGNOU, Ticket, Bill Payment, Excel aadi.

## Features
- Service search + category filter
- Har service ki detail, documents aur starting price
- WhatsApp order/enquiry form (koi server nahi chahiye)
- FAQ + sarkari website na hone ka clear disclaimer
- Mobile friendly

## Apni detail badlein
`index.html` ke neeche script me `CONFIG` badlein:
- `shopName` — apni dukaan/website ka naam
- `whatsapp` — apna WhatsApp number (91 ke saath, bina +)
- `city`, `email`

Prices `SERVICES` list me badal sakte hain.

## GitHub par live karein (GitHub Pages)
1. GitHub par naya repository banayein (jaise `tasknest`)
2. `index.html` aur `README.md` upload/push karein
3. Repo → Settings → Pages → Branch: `main`, Folder: `/ (root)` → Save
4. Kuch minute me website `https://<username>.github.io/tasknest/` par live hogi
5. Apna domain (jaise .in / .me) baad me Pages settings se jod sakte hain

## Dhyan dein
- Ye private seva hai, sarkari website nahi — disclaimer website par diya hai
- Customer se OTP/password kabhi na mangein
- Banking/money-transfer jaisi regulated seva sirf authorized CSC/BC point se hi karein
