# Builds the QRify pages (English + Bangla). Run: python qrify/_build.py
# Jekyll on GitHub Pages ignores files that start with "_", so this script is not published.
import json, os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://nasirsunny50.github.io/qrify/"
PLAY = "https://play.google.com/store/apps/details?id=com.intellicraft.qrify"
QR_SVG = open(os.path.join(HERE, "hero-qr.svg"), encoding="utf-8").read()


def play(src):
    return PLAY + "&referrer=utm_source%3Dnasirsunny50.github.io%26utm_medium%3D" + src


CSS = """
:root{--brand:#6b4cf5;--brand-2:#ff5f93;--brand-ink:#3f25b8;--brand-soft:#f1edff}
body:lang(bn),:lang(bn) body{font-family:"Hind Siliguri","Inter",system-ui,sans-serif;line-height:1.8}
:lang(bn) h1,:lang(bn) h2,:lang(bn) h3,:lang(bn) summary{font-family:"Anek Bangla","Sora",sans-serif;letter-spacing:0}
:lang(bn) h1{line-height:1.2}
.hero{background:linear-gradient(180deg,#f1edff 0%,#fff 62%)}
.hl{background:linear-gradient(90deg,var(--brand),var(--brand-2));-webkit-background-clip:text;background-clip:text;color:transparent}
.wm{display:flex;align-items:center;gap:10px;text-decoration:none;font:800 23px/1 "Sora",sans-serif;letter-spacing:-.02em;color:var(--ink)}
.wm img{width:34px;height:34px;border-radius:9px}
footer .wm{color:#fff}
nav .lang{display:inline-flex!important;padding:7px 13px;border:1px solid var(--line);border-radius:10px;font-weight:600;color:var(--ink);background:#fff}
.btn.play{background:#0b0b0f;color:#fff;padding:10px 22px 10px 16px;gap:12px;text-align:left;line-height:1.1;border-radius:12px;
  box-shadow:inset 0 0 0 1px #5f6368,0 4px 0 #26262b,0 14px 26px -12px rgba(11,11,15,.6)}
.btn.play:hover{background:#1c1c22;box-shadow:inset 0 0 0 1px #80868b,0 5px 0 #26262b,0 18px 30px -12px rgba(11,11,15,.6)}
.btn.play:active{transform:translateY(4px);box-shadow:inset 0 0 0 1px #5f6368,0 0 0 #26262b}
.btn.play svg{width:28px;height:28px;flex:none}
.btn.play small{display:block;margin:0 0 2px;color:#fff;opacity:.9;font:600 10.5px/1.1 "Inter",sans-serif;letter-spacing:.07em;text-transform:uppercase}
:lang(bn) .btn.play small{text-transform:none;letter-spacing:0;font-size:12px}
.btn.play b{display:block;color:#fff;font:600 20px/1.1 "Inter",sans-serif;letter-spacing:-.01em}
.get .btn.play{box-shadow:inset 0 0 0 1px #8a8f98,0 4px 0 #000,0 14px 26px -12px #000}
.btn{background:linear-gradient(135deg,var(--brand),#8b5cf6 55%,var(--brand-2))}
.btn:hover{background:linear-gradient(135deg,var(--brand-ink),var(--brand) 60%,var(--brand-2))}
.free{display:block;margin-top:14px;color:var(--muted);font-size:14px}
/* 3D coverflow of the store images */
.fan{position:relative;height:clamp(380px,46vw,560px);max-width:1080px;margin:56px auto 0;perspective:1600px}
.fan .stage-inner{position:absolute;inset:0;transform-style:preserve-3d}
.poster{position:absolute;left:50%;top:0;width:clamp(170px,22vw,270px);aspect-ratio:540/960;border-radius:22px;overflow:hidden;
  box-shadow:0 40px 70px -30px rgba(40,20,120,.55),0 0 0 1px rgba(255,255,255,.4) inset;
  transform:translateX(calc(-50% + var(--x))) translateZ(var(--z)) rotateY(var(--ry));transition:transform .8s cubic-bezier(.2,.7,.2,1)}
.poster img{width:100%;height:100%;object-fit:cover;display:block}
.p0{--x:0px;--z:90px;--ry:0deg;z-index:5}
.p1{--x:-58%;--z:-10px;--ry:24deg;z-index:4}.p2{--x:58%;--z:-10px;--ry:-24deg;z-index:4}
.p3{--x:-108%;--z:-130px;--ry:32deg;z-index:3}.p4{--x:108%;--z:-130px;--ry:-32deg;z-index:3}
.fan:not(.in) .poster{--x:0px!important;--ry:0deg!important}
.qrfloat{position:absolute;right:1%;bottom:4%;z-index:9;width:200px;padding:14px;border-radius:20px;background:#fff;text-align:center;
  box-shadow:0 30px 60px -20px rgba(40,20,120,.5),0 0 0 1px var(--line);transform:translateZ(220px)}
.qrfloat svg{width:100%;display:block;border-radius:10px}
.qrfloat p{margin:8px 0 0;font-size:12px;line-height:1.4;color:var(--muted)}
.chip.c1{left:2%;top:14%}
.pts{display:flex;flex-wrap:wrap;justify-content:center;gap:10px 26px;list-style:none;padding:0;margin:0;color:var(--muted);font-size:15px;font-weight:500}
.pts li{display:flex;align-items:center;gap:8px}
.pts li::before{content:"";width:20px;height:20px;border-radius:6px;background:var(--brand) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m5 12.5 4.5 4.5L19 7.5'/%3E%3C/svg%3E") center/13px no-repeat;box-shadow:0 2px 0 var(--brand-ink)}
a.card{display:block;text-decoration:none;color:inherit}
.card .more{display:inline-block;margin-top:14px;font-weight:700;color:var(--brand)}
/* screenshots row */
.flow{display:flex;gap:26px;overflow-x:auto;padding:30px 6px 40px;scroll-snap-type:x mandatory;perspective:1400px}
.flow figure{margin:0;flex:none;width:230px;scroll-snap-align:center}
.flow img{width:100%;border-radius:20px;display:block;box-shadow:0 30px 50px -26px rgba(40,20,120,.55);transform:rotateY(-14deg);transition:transform .5s cubic-bezier(.2,.7,.2,1)}
.flow figure:hover img{transform:rotateY(0) translateY(-8px) scale(1.03)}
/* closing band */
.get{display:grid;grid-template-columns:1.3fr .7fr;gap:48px;align-items:center;padding:56px;border-radius:28px;color:#e9e6fb;
  background:linear-gradient(140deg,#1b1240,#2c1a6b 55%,#4b1d63);box-shadow:var(--sh-3);position:relative;overflow:hidden}
.get h2{color:#fff}.get p{color:#c9c3ee;margin:14px 0 26px;font-size:18px}
.get .qrcard{background:#fff;border-radius:22px;padding:16px;text-align:center;transform:perspective(900px) rotateY(-12deg) rotateX(4deg);transition:transform .6s;box-shadow:0 40px 70px -30px #000}
.get .qrcard:hover{transform:none}
.get .qrcard svg{width:100%;max-width:240px;display:block;margin:0 auto;border-radius:10px}
.get .qrcard p{margin:10px 0 0;font-size:13px;color:#5d5878}
/* guide pages */
.ghero .wrap{text-align:left}
.ghero h1{margin:0;max-width:20ch;font-size:clamp(34px,5vw,58px)}
.ghero .lead{margin:20px 0 0}
.crumb{display:block;font-size:14px;color:var(--muted);margin-bottom:18px}.crumb a{display:inline!important;color:var(--muted)}
summary::after{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%236b4cf5' stroke-width='2.6' stroke-linecap='round'%3E%3Cpath d='M12 5v14M5 12h14'/%3E%3C/svg%3E")}
.gbody{display:grid;grid-template-columns:1.35fr .65fr;gap:64px;align-items:start}
.howto{list-style:none;padding:0;margin:0;counter-reset:h;display:grid;gap:16px}
.howto li{counter-increment:h;display:grid;grid-template-columns:52px 1fr;gap:18px;align-items:start;padding:20px 22px;background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:var(--sh-1)}
.howto li::before{content:counter(h);display:grid;place-items:center;width:46px;height:46px;border-radius:13px;font:800 20px/1 "Sora",sans-serif;color:#fff;
  background:linear-gradient(145deg,#8b5cf6,var(--brand));box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 5px 0 var(--brand-ink),0 14px 22px -8px rgba(107,76,245,.7)}
.howto b{display:block;font:600 18px/1.35 "Sora",sans-serif;color:var(--ink);margin-bottom:4px}
:lang(bn) .howto b{font-family:"Anek Bangla","Sora",sans-serif}
.howto span{color:var(--muted)}
.tip{margin-top:28px;padding:24px 26px;border-radius:18px;background:linear-gradient(160deg,#fff8e8,#fff3d6);border:1px solid #f3d9a4;box-shadow:var(--sh-1)}
.tip h2{font-size:20px;margin-bottom:10px}
.tip ul{margin:0;padding-left:20px;display:grid;gap:8px;color:#5b4a26}
.side{position:sticky;top:100px;perspective:1400px}
.side img{width:100%;max-width:300px;margin:0 auto;border-radius:24px;box-shadow:var(--sh-3);transform:rotateY(-16deg) rotateX(5deg);transition:transform .8s cubic-bezier(.2,.7,.2,1)}
.side:hover img{transform:none}
@media(max-width:960px){
  nav .lang{padding:6px 10px}
  .fan{height:auto;aspect-ratio:auto;margin-top:40px;padding-bottom:20px}
  .fan .stage-inner{position:relative;display:flex;justify-content:center}
  .poster{position:relative;left:auto;transform:none!important;width:min(62vw,250px)}
  .poster.p1,.poster.p2,.poster.p3,.poster.p4{display:none}
  .qrfloat,.chip.c1{display:none}
  .get{grid-template-columns:1fr;padding:30px 22px;gap:30px}
  .gbody{grid-template-columns:1fr;gap:36px}.side{position:static}
}
"""

PLAY_ICON = '<svg viewBox="0 0 512 512" aria-hidden="true"><path fill="#00c3ff" d="M64 32 288 256 64 480Z"/><path fill="#00e676" d="M64 32 352 200 288 256Z"/><path fill="#ffc400" d="M352 200 448 256 352 312 288 256Z"/><path fill="#ff3d47" d="M64 480 288 256 352 312Z"/></svg>'

T = {
    "en": {
        "htmllang": "en", "other": "bn", "other_label": "বাংলা",
        "get": "Get it on", "gp": "Google Play",
        "free": "Free · No ads · No account",
        "home_title": "QRify: Free Logo QR Code Maker & QR Scanner for Android",
        "home_desc": "Make a QR code with your shop logo and brand colors for your menu, Wi-Fi, payment number or Facebook page. Free, no ads, no account. Also scans QR codes and barcodes.",
        "hero_tag": "Free Android app",
        "hero_h1": "Make a QR code with your logo, in a minute.",
        "hero_lead": "QRify puts your shop logo and brand colors on a QR code for your menu, Wi-Fi, payment number or Facebook page. It also scans QR codes and barcodes. No ads, no account.",
        "hero_pts": ["Logo in the middle", "Your brand colors", "Works offline"],
        "qr_note": "This QR has a logo in it. Scan it with your phone camera to open QRify on Google Play.",
        "guides_h": "Step-by-step guides",
        "read": "Read the guide →",
        "feat_h": "What QRify does",
        "feats": [
            ("🖼️", "Logo QR codes", "Put your logo or a ready-made icon in the center. Pick the size and a circle, rounded or square shape."),
            ("🎨", "Brand colors", "10 code colors, 6 backgrounds, or any HEX color. It warns you if a color is too light to scan."),
            ("📷", "Scanner", "QR codes and 10 barcode types, from the camera or a photo in your gallery. Flashlight included."),
            ("📶", "Wi-Fi in one tap", "Scan a Wi-Fi QR and join without typing the password. Make your own for guests."),
            ("🕘", "History", "Everything you scan or make is saved on your phone. Search it anytime."),
            ("🔒", "Private", "No sign-in. Your history never leaves your phone. Only the camera permission is needed."),
        ],
        "shots_h": "Screenshots",
        "shots_alt": ["QRify home screen with scanner and generators", "Making a Wi-Fi QR code in QRify", "Barcode generator with six formats", "Saving and sharing a QR code", "QRify features: fast, private and offline", "Scan history with search and filters"],
        "faq_h": "Questions",
        "faq": [
            ("Is QRify free?", "Yes. All features are free and there are no ads. You can leave an optional tip in the app if you like it, but it doesn't unlock anything."),
            ("Will a QR code with a logo still scan?", "Yes. QRify makes logo QR codes with high error correction, so part of the code can be covered and it still reads. Keep the logo at a moderate size and test it with another phone before you print."),
            ("Does the QR code expire?", "No. The code holds your link or Wi-Fi details directly. There's no server in between, so it works as long as the link itself works."),
            ("Is there an iPhone version?", "Not yet. QRify is on Android. The QR codes you make can be scanned by any phone, iPhone included."),
        ],
        "cta_h": "Make your first logo QR",
        "cta_p": "Free on Android. No ads, no account.",
        "foot_made": "QRify by IntelliCraft Technologies",
        "foot_dev": "Built by Md. Nasir Uddin",
        "privacy": "Privacy",
        "home": "QRify",
        "guides": "Guides",
        "tips": "Tips",
        "more_h": "More guides",
        "minutes": "3 min read",
    },
    "bn": {
        "htmllang": "bn", "other": "en", "other_label": "English",
        "get": "ডাউনলোড করুন", "gp": "Google Play থেকে",
        "free": "ফ্রি · কোনো বিজ্ঞাপন নেই · অ্যাকাউন্ট লাগে না",
        "home_title": "QRify: লোগোসহ QR কোড বানান ফ্রিতে, Android অ্যাপ",
        "home_desc": "দোকানের লোগো আর ব্র্যান্ডের রঙ দিয়ে QR কোড বানান: মেনু, Wi-Fi, বিকাশ/নগদ নম্বর বা ফেসবুক পেজের জন্য। ফ্রি, বিজ্ঞাপন নেই। QR আর বারকোড স্ক্যানও করে।",
        "hero_tag": "ফ্রি Android অ্যাপ",
        "hero_h1": "নিজের লোগো দিয়ে QR কোড বানান, এক মিনিটে।",
        "hero_lead": "QRify দিয়ে মেনু, Wi-Fi, পেমেন্ট নম্বর বা ফেসবুক পেজের QR কোডে দোকানের লোগো আর নিজের রঙ বসাতে পারবেন। QR কোড আর বারকোড স্ক্যানও করা যায়। বিজ্ঞাপন নেই, অ্যাকাউন্ট খুলতে হয় না।",
        "hero_pts": ["মাঝখানে লোগো", "নিজের ব্র্যান্ডের রঙ", "ইন্টারনেট ছাড়াও চলে"],
        "qr_note": "এই QR কোডেও লোগো বসানো আছে। ফোনের ক্যামেরা দিয়ে স্ক্যান করলে Google Play তে QRify খুলবে।",
        "guides_h": "ধাপে ধাপে গাইড",
        "read": "গাইডটা পড়ুন →",
        "feat_h": "QRify দিয়ে যা করা যায়",
        "feats": [
            ("🖼️", "লোগোসহ QR", "মাঝখানে নিজের লোগো বা তৈরি আইকন বসান। সাইজ ঠিক করুন, গোল, রাউন্ডেড বা চারকোনা আকার বেছে নিন।"),
            ("🎨", "ব্র্যান্ডের রঙ", "১০টা কোডের রঙ, ৬টা ব্যাকগ্রাউন্ড, অথবা যেকোনো HEX রঙ। রঙ বেশি হালকা হলে অ্যাপ সাবধান করে দেয়।"),
            ("📷", "স্ক্যানার", "QR কোড আর ১০ ধরনের বারকোড, ক্যামেরা বা গ্যালারির ছবি থেকে। অন্ধকারে ফ্ল্যাশলাইট আছে।"),
            ("📶", "এক চাপে Wi-Fi", "Wi-Fi QR স্ক্যান করলেই কানেক্ট, পাসওয়ার্ড টাইপ করতে হয় না। অতিথিদের জন্য নিজেও বানাতে পারবেন।"),
            ("🕘", "হিস্ট্রি", "যা স্ক্যান করেন বা বানান, সব ফোনে সেভ থাকে। পরে খুঁজে নিতে পারবেন।"),
            ("🔒", "প্রাইভেসি", "লগইন লাগে না। হিস্ট্রি ফোনের বাইরে যায় না। শুধু স্ক্যানের জন্য ক্যামেরার অনুমতি লাগে।"),
        ],
        "shots_h": "স্ক্রিনশট",
        "shots_alt": ["QRify এর হোম স্ক্রিন", "QRify এ Wi-Fi QR কোড বানানো", "ছয় ধরনের বারকোড জেনারেটর", "QR কোড সেভ আর শেয়ার", "QRify: দ্রুত, প্রাইভেট, অফলাইন", "সার্চ আর ফিল্টারসহ স্ক্যান হিস্ট্রি"],
        "faq_h": "প্রশ্ন ও উত্তর",
        "faq": [
            ("QRify কি ফ্রি?", "হ্যাঁ। সব ফিচার ফ্রি, কোনো বিজ্ঞাপনও নেই। ভালো লাগলে অ্যাপের ভেতর থেকে ইচ্ছামতো টিপ দিতে পারেন, তবে তাতে নতুন কিছু খোলে না।"),
            ("লোগো বসালে QR কি স্ক্যান হবে?", "হবে। QRify লোগোসহ QR বানায় হাই এরর-কারেকশন দিয়ে, তাই কোডের কিছু অংশ ঢাকা পড়লেও পড়া যায়। লোগো মাঝারি সাইজে রাখুন, আর প্রিন্টের আগে অন্য একটা ফোন দিয়ে স্ক্যান করে দেখে নিন।"),
            ("QR কোডের কি মেয়াদ শেষ হয়?", "না। লিংক বা Wi-Fi এর তথ্য সরাসরি কোডের ভেতরেই থাকে, মাঝে কোনো সার্ভার নেই। লিংকটা যতদিন চালু থাকবে, QR ও ততদিন কাজ করবে।"),
            ("iPhone এ কি পাওয়া যায়?", "এখনো না, QRify শুধু Android এ। তবে আপনার বানানো QR যেকোনো ফোনে স্ক্যান হবে, iPhone এও।"),
        ],
        "cta_h": "প্রথম লোগো QR টা বানিয়ে ফেলুন",
        "cta_p": "Android এ ফ্রি। বিজ্ঞাপন নেই, অ্যাকাউন্ট লাগে না।",
        "foot_made": "QRify · IntelliCraft Technologies",
        "foot_dev": "বানিয়েছেন মো. নাসির উদ্দিন",
        "privacy": "প্রাইভেসি",
        "home": "QRify",
        "guides": "গাইড",
        "tips": "কাজের টিপস",
        "more_h": "আরও গাইড",
        "minutes": "৩ মিনিটে পড়া যায়",
    },
}

GUIDES = [
    {
        "slug": "logo-qr-code", "ico": "🖼️", "shot": "s2",
        "en": {
            "card": ("Logo QR code", "Put your shop logo in the middle of a QR code and match it to your brand colors."),
            "title": "How to Make a QR Code with Your Logo (Free, Android)",
            "desc": "Add your shop logo to the center of a QR code, pick brand colors and save it in high resolution. A free step-by-step guide using the QRify app on Android.",
            "h1": "How to make a QR code with your logo",
            "intro": "A plain black QR code works, but one with your logo tells people whose it is before they scan. Here's how to make one for free on an Android phone with QRify. It takes about a minute.",
            "steps": [
                ("Install QRify and open QR Generator", "Get QRify from Google Play. On the home screen, tap QR Generator."),
                ("Choose what the QR opens", "Pick URL for a website or Facebook page, WiFi for your network, Contact for a contact card, or Text. Fill in the details."),
                ("Tap Generate QR Code", "Your QR code appears below the form."),
                ("Add your logo", "Open the Logo tab and tap Your logo to pick it from your gallery. No logo file? Choose a ready-made icon such as a store, café or Wi-Fi sign."),
                ("Set the size and shape", "Use the Size slider and pick a circle, rounded or square shape. A medium size scans best."),
                ("Pick your colors", "Open the Colors tab and choose a code color and a background, or type your brand's HEX code. If you see a contrast warning, make the code darker."),
                ("Save or share", "Tap Save to keep a high-resolution copy in your gallery, or Share to send it on WhatsApp, Messenger or email."),
            ],
            "tips": [
                "Scan it with a second phone before you print. It takes five seconds and saves a reprint.",
                "Dark code on a light background is the safest choice. Light codes on dark backgrounds fail on some cameras.",
                "For a table card or sticker, print the QR at least 3 cm wide. On a poster read from a few steps away, go bigger.",
                "Use a square or round version of your logo. Long, thin logos get too small in the middle.",
            ],
        },
        "bn": {
            "card": ("লোগোসহ QR কোড", "QR কোডের মাঝখানে দোকানের লোগো বসান, রঙ মেলান নিজের ব্র্যান্ডের সাথে।"),
            "title": "লোগোসহ QR কোড বানানোর নিয়ম (ফ্রি, Android)",
            "desc": "QR কোডের মাঝখানে দোকানের লোগো বসিয়ে, নিজের রঙ দিয়ে হাই রেজোলিউশনে সেভ করুন। QRify অ্যাপ দিয়ে ধাপে ধাপে বাংলা গাইড।",
            "h1": "লোগোসহ QR কোড বানাবেন যেভাবে",
            "intro": "সাধারণ কালো QR কোডও কাজ করে। কিন্তু মাঝখানে লোগো থাকলে স্ক্যানের আগেই মানুষ বুঝে যায় কোডটা কার। QRify দিয়ে Android ফোনেই ফ্রিতে এমন QR বানানো যায়, সময় লাগে এক মিনিটের মতো।",
            "steps": [
                ("QRify ইনস্টল করে QR Generator খুলুন", "Google Play থেকে QRify নামিয়ে নিন। হোম স্ক্রিনে QR Generator এ চাপ দিন।"),
                ("QR টা কী খুলবে, সেটা বাছুন", "ওয়েবসাইট বা ফেসবুক পেজের জন্য URL, Wi-Fi এর জন্য WiFi, কন্টাক্ট কার্ডের জন্য Contact, আর লেখার জন্য Text। তারপর তথ্যগুলো লিখুন।"),
                ("Generate QR Code চাপুন", "ফর্মের নিচে QR কোড চলে আসবে।"),
                ("লোগো বসান", "Logo ট্যাব খুলে Your logo তে চাপ দিন, গ্যালারি থেকে লোগো বেছে নিন। লোগোর ফাইল না থাকলে দোকান, ক্যাফে বা Wi-Fi এর মতো তৈরি আইকন নিতে পারেন।"),
                ("সাইজ আর আকার ঠিক করুন", "Size স্লাইডার দিয়ে সাইজ ঠিক করুন, তারপর গোল, রাউন্ডেড বা চারকোনা আকার বাছুন। মাঝারি সাইজে সবচেয়ে ভালো স্ক্যান হয়।"),
                ("রঙ বাছুন", "Colors ট্যাবে কোডের রঙ আর ব্যাকগ্রাউন্ড বাছুন, অথবা ব্র্যান্ডের HEX কোড লিখে দিন। কনট্রাস্টের সতর্কতা দেখালে কোডের রঙ আরেকটু গাঢ় করুন।"),
                ("সেভ বা শেয়ার করুন", "Save চাপলে হাই রেজোলিউশনে গ্যালারিতে সেভ হবে। Share দিয়ে সরাসরি WhatsApp, Messenger বা ইমেইলে পাঠাতে পারবেন।"),
            ],
            "tips": [
                "প্রিন্টের আগে অন্য একটা ফোন দিয়ে স্ক্যান করে দেখুন। পাঁচ সেকেন্ডের কাজ, কিন্তু আবার প্রিন্ট করার খরচ বাঁচে।",
                "হালকা ব্যাকগ্রাউন্ডে গাঢ় কোড সবচেয়ে নিরাপদ। গাঢ় ব্যাকগ্রাউন্ডে হালকা কোড অনেক ক্যামেরা পড়তে পারে না।",
                "টেবিল কার্ড বা স্টিকারে QR অন্তত ৩ সেমি চওড়া রাখুন। দূর থেকে পড়ার পোস্টারে আরও বড় দিন।",
                "লোগোর চারকোনা বা গোল সংস্করণ ব্যবহার করুন। লম্বা, সরু লোগো মাঝখানে অনেক ছোট হয়ে যায়।",
            ],
        },
    },
    {
        "slug": "menu-qr-code", "ico": "🍽️", "shot": "s4",
        "en": {
            "card": ("Restaurant menu QR", "Put your menu online, turn the link into a branded QR and place it on every table."),
            "title": "How to Make a Menu QR Code for Your Restaurant (Free)",
            "desc": "Turn your restaurant or café menu into a QR code with your logo. Upload the menu, copy the link and make a branded QR with the free QRify app. Update prices without reprinting.",
            "h1": "How to make a QR code for your restaurant menu",
            "intro": "A menu QR on each table lets customers open the menu on their own phone. You don't need a website for it. Here's how to do it with a free Google Drive link and QRify.",
            "steps": [
                ("Put the menu online", "Take clear photos of the menu or save it as a PDF. Upload it to Google Drive, open Share and set General access to Anyone with the link. You can also post it on your Facebook page or website."),
                ("Copy the link", "In Drive, tap Copy link. On Facebook, copy the link of the post or photo album."),
                ("Make a URL QR in QRify", "Open QR Generator, choose URL, paste the link and tap Generate QR Code."),
                ("Add your logo", "In the Logo tab, add your restaurant's logo or pick the café or restaurant icon."),
                ("Match your colors", "In the Colors tab, use the colors of your signboard or menu."),
                ("Save and print", "Tap Save to get a high-resolution image. Print it on table cards or stickers with a short line like \"Scan for the menu\"."),
            ],
            "tips": [
                "Prices changed? In Google Drive, open the file's Manage versions and upload the new menu there. The link stays the same, so you don't need to reprint the QR.",
                "Make sure the Drive file is set to Anyone with the link. Otherwise customers will see a \"request access\" page.",
                "Keep the PDF small (under 5 MB) so it opens fast on mobile data.",
                "Put the QR where people sit, at eye level: table stands, the wall by the counter, or the takeaway bag.",
            ],
        },
        "bn": {
            "card": ("রেস্টুরেন্টের মেনু QR", "মেনু অনলাইনে রেখে লিংকটা লোগোসহ QR বানান, প্রতিটা টেবিলে রেখে দিন।"),
            "title": "রেস্টুরেন্টের মেনুর QR কোড বানানোর নিয়ম (ফ্রি)",
            "desc": "রেস্টুরেন্ট বা ক্যাফের মেনু লোগোসহ QR কোডে বানান। মেনু আপলোড করে লিংক কপি করুন, তারপর ফ্রি QRify অ্যাপে QR বানান। দাম বদলালেও আবার প্রিন্ট লাগবে না।",
            "h1": "রেস্টুরেন্টের মেনুর QR কোড বানাবেন যেভাবে",
            "intro": "টেবিলে মেনুর QR থাকলে কাস্টমার নিজের ফোনেই মেনু দেখে নিতে পারে। এর জন্য ওয়েবসাইট লাগে না। ফ্রি Google Drive লিংক আর QRify দিয়েই কাজটা হয়ে যায়।",
            "steps": [
                ("মেনু অনলাইনে রাখুন", "মেনুর পরিষ্কার ছবি তুলুন, বা PDF বানান। Google Drive এ আপলোড করে Share খুলুন, General access এ Anyone with the link দিন। চাইলে ফেসবুক পেজ বা ওয়েবসাইটেও পোস্ট করতে পারেন।"),
                ("লিংক কপি করুন", "Drive এ Copy link চাপুন। ফেসবুকে পোস্ট বা অ্যালবামের লিংক কপি করুন।"),
                ("QRify তে URL QR বানান", "QR Generator খুলে URL বাছুন, লিংক পেস্ট করে Generate QR Code চাপুন।"),
                ("লোগো বসান", "Logo ট্যাবে রেস্টুরেন্টের লোগো দিন, অথবা ক্যাফে বা রেস্টুরেন্টের আইকন বেছে নিন।"),
                ("রঙ মেলান", "Colors ট্যাবে সাইনবোর্ড বা মেনুর রঙের সাথে মিলিয়ে রঙ দিন।"),
                ("সেভ করে প্রিন্ট করুন", "Save চাপলে হাই রেজোলিউশনের ছবি পাবেন। টেবিল কার্ড বা স্টিকারে প্রিন্ট করুন, সাথে ছোট করে লিখে দিন \"মেনু দেখতে স্ক্যান করুন\"।"),
            ],
            "tips": [
                "দাম বদলেছে? Google Drive এ ফাইলের Manage versions খুলে নতুন মেনুটা সেখানে আপলোড করুন। লিংক একই থাকবে, QR আবার প্রিন্ট করতে হবে না।",
                "Drive এর ফাইলে Anyone with the link দেওয়া আছে কিনা দেখে নিন। না থাকলে কাস্টমার \"request access\" পেজ দেখবে।",
                "PDF ছোট রাখুন (৫ MB এর কম), যাতে মোবাইল ডেটাতেও তাড়াতাড়ি খোলে।",
                "QR রাখুন যেখানে মানুষ বসে, চোখের সামনে: টেবিল স্ট্যান্ড, কাউন্টারের পাশের দেয়াল, বা পার্সেলের ব্যাগে।",
            ],
        },
    },
    {
        "slug": "wifi-qr-code", "ico": "📶", "shot": "s2",
        "en": {
            "card": ("Wi-Fi QR code", "Let guests join your Wi-Fi by scanning, no password typing."),
            "title": "How to Make a Wi-Fi QR Code (Free, Android)",
            "desc": "Make a QR code for your Wi-Fi so guests can join by scanning, without typing the password. Add your logo and print it. Free guide with the QRify app.",
            "h1": "How to make a Wi-Fi QR code",
            "intro": "Spelling out a Wi-Fi password to every guest gets old fast. A Wi-Fi QR code lets them join by pointing their camera at it. Here's how to make one with your logo in QRify.",
            "steps": [
                ("Open QR Generator and choose WiFi", "In QRify, tap QR Generator, then pick WiFi."),
                ("Type the network name", "Enter the Network Name (SSID) exactly as it shows on your phone. Capital and small letters matter."),
                ("Enter the password and security type", "Type the password and choose the Security Type: WPA for almost all routers (WPA2 and WPA3 included), WEP only for very old ones, None for an open network. If your network is hidden, tick Hidden network."),
                ("Tap Generate QR Code", "The Wi-Fi QR appears below."),
                ("Add a logo or the Wi-Fi icon", "In the Logo tab, add your shop logo or pick the Wi-Fi icon, so people know what the code is for."),
                ("Save and put it up", "Save it, print it, and place it by the counter or on the wall. Guests scan it with their camera app and tap Join or Connect."),
            ],
            "tips": [
                "Test it on a phone that has never joined the network before. A phone that already knows the password can hide a mistake.",
                "If you change the Wi-Fi password, make a new QR. The old one will stop working.",
                "For a shop or café, a separate guest network is safer than sharing your main one.",
                "Never put your router's admin password on a QR, only the Wi-Fi password.",
            ],
        },
        "bn": {
            "card": ("Wi-Fi QR কোড", "অতিথিরা স্ক্যান করেই Wi-Fi এ যুক্ত হবে, পাসওয়ার্ড বলতে হবে না।"),
            "title": "Wi-Fi এর QR কোড বানানোর নিয়ম (ফ্রি, Android)",
            "desc": "Wi-Fi এর QR কোড বানান, অতিথিরা পাসওয়ার্ড টাইপ না করেই স্ক্যান করে কানেক্ট হবে। লোগো বসিয়ে প্রিন্ট করুন। QRify অ্যাপ দিয়ে ফ্রি বাংলা গাইড।",
            "h1": "Wi-Fi এর QR কোড বানাবেন যেভাবে",
            "intro": "প্রত্যেক অতিথিকে বানান করে Wi-Fi পাসওয়ার্ড বলা বিরক্তিকর। Wi-Fi QR থাকলে তারা শুধু ক্যামেরা ধরেই কানেক্ট হয়ে যায়। QRify দিয়ে লোগোসহ এমন QR বানানোর নিয়ম নিচে দেওয়া হলো।",
            "steps": [
                ("QR Generator খুলে WiFi বাছুন", "QRify এ QR Generator এ চাপ দিন, তারপর WiFi বেছে নিন।"),
                ("নেটওয়ার্কের নাম লিখুন", "Network Name (SSID) ঠিক যেভাবে ফোনে দেখায়, সেভাবেই লিখুন। বড় হাতের আর ছোট হাতের অক্ষরের পার্থক্য আছে।"),
                ("পাসওয়ার্ড আর সিকিউরিটি টাইপ দিন", "পাসওয়ার্ড লিখে Security Type বাছুন: প্রায় সব রাউটারের জন্য WPA (WPA2, WPA3 এর জন্যও এটাই), খুব পুরোনো রাউটার হলে WEP, আর পাসওয়ার্ড ছাড়া নেটওয়ার্ক হলে None। নেটওয়ার্ক লুকানো থাকলে Hidden network এ টিক দিন।"),
                ("Generate QR Code চাপুন", "নিচে Wi-Fi এর QR চলে আসবে।"),
                ("লোগো বা Wi-Fi আইকন দিন", "Logo ট্যাবে দোকানের লোগো দিন, অথবা Wi-Fi আইকন বাছুন, যাতে দেখেই বোঝা যায় কোডটা কিসের।"),
                ("সেভ করে লাগিয়ে দিন", "সেভ করে প্রিন্ট করুন, কাউন্টারের পাশে বা দেয়ালে লাগান। অতিথিরা ক্যামেরা দিয়ে স্ক্যান করে Join বা Connect চাপলেই হবে।"),
            ],
            "tips": [
                "এমন একটা ফোনে টেস্ট করুন যেটা আগে কখনো এই Wi-Fi এ যুক্ত হয়নি। যে ফোনে পাসওয়ার্ড আগে থেকেই সেভ আছে, সেটা ভুলটা ধরতে দেয় না।",
                "Wi-Fi পাসওয়ার্ড বদলালে নতুন QR বানান। পুরোনোটা আর কাজ করবে না।",
                "দোকান বা ক্যাফের জন্য আলাদা গেস্ট নেটওয়ার্ক রাখা মূল নেটওয়ার্ক দেওয়ার চেয়ে নিরাপদ।",
                "রাউটারের অ্যাডমিন পাসওয়ার্ড কখনো QR এ দেবেন না, শুধু Wi-Fi এর পাসওয়ার্ড।",
            ],
        },
    },
]

e = html.escape


def url_for(lang, slug=""):
    p = BASE + ("bn/" if lang == "bn" else "")
    return p + (slug + "/" if slug else "")


def rel(lang, depth):
    return "../" * depth


UI = {
    "en": {"nav_guides": "Guides", "nav_feat": "Features", "nav_faq": "FAQ", "get_app": "Get the app",
           "guides_tag": "Guides", "feat_tag": "Features", "shots_tag": "Screenshots", "faq_tag": "FAQ",
           "product": "QRify", "app": "App", "more_products": "More products", "steps_tag": "Step by step"},
    "bn": {"nav_guides": "গাইড", "nav_feat": "ফিচার", "nav_faq": "প্রশ্ন", "get_app": "অ্যাপটি নিন",
           "guides_tag": "গাইড", "feat_tag": "ফিচার", "shots_tag": "স্ক্রিনশট", "faq_tag": "প্রশ্ন ও উত্তর",
           "product": "QRify", "app": "অ্যাপ", "more_products": "আরও প্রোডাক্ট", "steps_tag": "ধাপে ধাপে"},
}
MORE = [("HRM Craft", "hrm/"), ("StoreCraft", "storecraft/"), ("Face Defender", "face-defender/"), ("CraftBot", "craftbot/"), ("Cameriqo", "cameriqo/")]


def btn(t, src, root):
    return f'<a class="btn play" href="{e(play(src))}" rel="noopener">{PLAY_ICON}<span><small>{e(t["get"])}</small><b>{e(t["gp"])}</b></span></a>'


def page(lang, slug, title, desc, body, ld, depth):
    t, u = T[lang], UI[lang]
    r = rel(lang, depth)  # path back to /qrify/
    other = url_for(t["other"], slug)
    alt_en, alt_bn = url_for("en", slug), url_for("bn", slug)
    home = r + ("bn/" if lang == "bn" else "")
    site = r + "../"
    more = "".join(f'<a href="{site}{p}">{e(n)}</a>' for n, p in MORE)
    guide_links = "".join(f'<a href="{home}{g["slug"]}/">{e(g[lang]["card"][0])}</a>' for g in GUIDES)
    return f"""<!doctype html>
<html lang="{t['htmllang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url_for(lang, slug)}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="bn" href="{alt_bn}">
<link rel="alternate" hreflang="x-default" href="{alt_en}">
<meta name="theme-color" content="#6b4cf5">
<meta property="og:type" content="website">
<meta property="og:site_name" content="QRify">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url_for(lang, slug)}">
<meta property="og:image" content="{BASE}og.jpg">
<meta property="og:locale" content="{'bn_BD' if lang == 'bn' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{r}logo.png">
<link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Sora:wght@500;600;700;800&family=Anek+Bangla:wght@600;700&family=Hind+Siliguri:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{site}shared/product.css">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header><div class="wrap">
<a class="wm" href="{home}"><img src="{r}logo.png" alt="" width="34" height="34">QRify</a>
<nav aria-label="Main">
<a href="{home}#guides">{e(u['nav_guides'])}</a>
<a href="{home}#features">{e(u['nav_feat'])}</a>
<a href="{home}#faq">{e(u['nav_faq'])}</a>
<a class="lang" href="{other}" hreflang="{t['other']}" lang="{t['other']}">{t['other_label']}</a>
<a class="btn" href="{e(play('nav_' + lang))}" rel="noopener">{e(u['get_app'])}</a>
</nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<div class="f-top">
<div class="f-brand"><span class="wm"><img src="{r}logo.png" alt="" width="34" height="34">QRify</span><p>{e(t['cta_p'])}</p>{btn(t, 'footer_' + lang, r)}</div>
<nav class="f-col" aria-label="{e(u['nav_guides'])}"><h4>{e(u['nav_guides'])}</h4>{guide_links}</nav>
<nav class="f-col" aria-label="{e(u['app'])}"><h4>{e(u['app'])}</h4><a href="{home}#features">{e(u['nav_feat'])}</a><a href="{home}#faq">{e(u['nav_faq'])}</a><a href="{other}" hreflang="{t['other']}" lang="{t['other']}">{t['other_label']}</a></nav>
<nav class="f-col" aria-label="{e(u['more_products'])}"><h4>{e(u['more_products'])}</h4>{more}</nav>
</div>
<div class="f-bottom"><span>© 2026 QRify · <a href="https://www.intellicrafttechnologies.com/" target="_blank" rel="noopener">IntelliCraft Technologies</a></span><a href="{site}" target="_blank" rel="noopener">{e(t['foot_dev'])} ↗</a></div>
</div></footer>
<script src="{site}shared/product.js"></script>
</body>
</html>
"""


def app_ld(lang):
    t = T[lang]
    return {
        "@type": "SoftwareApplication",
        "name": "QRify: Logo QR Code Maker",
        "operatingSystem": "Android",
        "applicationCategory": "UtilitiesApplication",
        "description": t["home_desc"],
        "image": BASE + "logo-512.png",
        "downloadUrl": PLAY,
        "installUrl": PLAY,
        "inLanguage": lang,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": "IntelliCraft Technologies", "url": "https://www.intellicrafttechnologies.com/"},
    }


def qr_svg(t, r):
    return QR_SVG.replace('href="logo.png"', f'href="{r}logo.png"').replace("<svg ", f'<svg role="img" aria-label="{e(t["qr_note"])}" ', 1)


def build_home(lang):
    t, u = T[lang], UI[lang]
    depth = 1 if lang == "bn" else 0
    r = rel(lang, depth)
    qr = qr_svg(t, r)
    order = [(0, "p0"), (1, "p1"), (3, "p2"), (5, "p3"), (2, "p4")]  # which screenshot sits where in the fan
    posters = "".join(f'<div class="poster {c}"><img src="{r}shots/s{i+1}.webp" alt="{e(t["shots_alt"][i])}" width="540" height="960"{"" if c == "p0" else " loading=\"lazy\""} decoding="async"></div>' for i, c in order)
    cards = "".join(
        f'<a class="card" data-tilt="8" href="{g["slug"]}/"><div class="ico3d lift">{g["ico"]}</div><h3 class="lift">{e(g[lang]["card"][0])}</h3><p>{e(g[lang]["card"][1])}</p><span class="more">{e(t["read"])}</span></a>'
        for g in GUIDES)
    feats = "".join(f'<div class="card" data-tilt="8"><div class="ico3d lift">{i}</div><h3 class="lift">{e(h)}</h3><p>{e(p)}</p></div>' for i, h, p in t["feats"])
    shots = "".join(f'<figure><img src="{r}shots/s{i+1}.webp" alt="{e(a)}" width="540" height="960" loading="lazy" decoding="async"></figure>' for i, a in enumerate(t["shots_alt"]))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    pts = "".join(f"<li>{e(p)}</li>" for p in t["hero_pts"])
    body = f"""<section class="hero"><div class="wrap">
<span class="eyebrow"><i></i>{e(t['hero_tag'])}</span>
<h1><span class="hl">{e(t['hero_h1'])}</span></h1>
<p class="lead">{e(t['hero_lead'])}</p>
<div class="cta">{btn(t, 'home_' + lang, r)}</div>
<span class="free">{e(t['free'])}</span>
<div class="stage fan"><div class="stage-inner">{posters}
<div class="qrfloat">{qr}<p>{e(t['qr_note'])}</p></div>
<div class="chip c1"><span class="ci">✓</span><span><b>{e(t['hero_pts'][0])}</b><small>{e(t['hero_pts'][1])}</small></span></div>
</div></div>
</div><div class="hero-fade"></div></section>
<div class="trust"><div class="wrap"><ul class="pts">{pts}</ul></div></div>
<section id="guides"><div class="wrap"><div class="sec-head"><span class="ftag">{e(u['guides_tag'])}</span><h2>{e(t['guides_h'])}</h2></div><div class="cards3">{cards}</div></div></section>
<section id="features" class="alt-bg"><div class="wrap"><div class="sec-head"><span class="ftag">{e(u['feat_tag'])}</span><h2>{e(t['feat_h'])}</h2></div><div class="cards3">{feats}</div></div></section>
<section><div class="wrap"><div class="sec-head" style="margin-bottom:10px"><span class="ftag">{e(u['shots_tag'])}</span><h2>{e(t['shots_h'])}</h2></div><div class="flow">{shots}</div></div></section>
<section id="faq" class="alt-bg"><div class="wrap faq"><div class="sec-head"><span class="ftag">{e(u['faq_tag'])}</span><h2>{e(t['faq_h'])}</h2></div>{faq}</div></section>
<section><div class="wrap"><div class="get">
<div><h2>{e(t['cta_h'])}</h2><p>{e(t['cta_p'])}</p>{btn(t, 'home_bottom_' + lang, r)}</div>
<div class="qrcard">{qr}<p>{e(t['qr_note'])}</p></div>
</div></div></section>"""
    ld = {"@context": "https://schema.org", "@graph": [
        app_ld(lang),
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]},
    ]}
    out = os.path.join(HERE, "bn" if lang == "bn" else "", "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8", newline="\n").write(page(lang, "", t["home_title"], t["home_desc"], body, ld, depth))


def build_guide(lang, g):
    t, u = T[lang], UI[lang]
    c = g[lang]
    depth = 2 if lang == "bn" else 1
    r = rel(lang, depth)
    home = r + ("bn/" if lang == "bn" else "")
    steps = "".join(f"<li><div><b>{e(h)}</b><span>{e(p)}</span></div></li>" for h, p in c["steps"])
    tips = "".join(f"<li>{e(x)}</li>" for x in c["tips"])
    others = "".join(
        f'<a class="card" data-tilt="8" href="../{o["slug"]}/"><div class="ico3d lift">{o["ico"]}</div><h3 class="lift">{e(o[lang]["card"][0])}</h3><p>{e(o[lang]["card"][1])}</p><span class="more">{e(t["read"])}</span></a>'
        for o in GUIDES if o is not g)
    body = f"""<section class="hero ghero"><div class="wrap">
<nav class="crumb" aria-label="Breadcrumb"><a href="{home}">QRify</a> › {e(t['guides'])} · {e(t['minutes'])}</nav>
<span class="eyebrow"><i></i>{g['ico']} {e(u['steps_tag'])}</span>
<h1>{e(c['h1'])}</h1>
<p class="lead">{e(c['intro'])}</p>
</div></section>
<section style="padding-top:20px"><div class="wrap gbody">
<div><ol class="howto">{steps}</ol>
<div class="tip"><h2>💡 {e(t['tips'])}</h2><ul>{tips}</ul></div></div>
<div class="side"><img src="{r}shots/{g['shot']}.webp" alt="{e(c['card'][0])} · QRify" width="540" height="960" loading="lazy" decoding="async"></div>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="get">
<div><h2>{e(t['cta_h'])}</h2><p>{e(t['cta_p'])}</p>{btn(t, g['slug'] + '_' + lang, r)}</div>
<div class="qrcard">{qr_svg(t, r)}<p>{e(t['qr_note'])}</p></div>
</div></div></section>
<section class="alt-bg"><div class="wrap"><div class="sec-head"><span class="ftag">{e(u['guides_tag'])}</span><h2>{e(t['more_h'])}</h2></div><div class="cards3" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))">{others}</div></div></section>"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "HowTo", "name": c["h1"], "description": c["desc"], "inLanguage": lang,
         "tool": [{"@type": "HowToTool", "name": "QRify (Android)"}],
         "step": [{"@type": "HowToStep", "position": i + 1, "name": h, "text": p} for i, (h, p) in enumerate(c["steps"])]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "QRify", "item": url_for(lang)},
            {"@type": "ListItem", "position": 2, "name": c["h1"], "item": url_for(lang, g["slug"])}]},
        app_ld(lang),
    ]}
    out = os.path.join(HERE, "bn" if lang == "bn" else "", g["slug"], "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8", newline="\n").write(page(lang, g["slug"], c["title"], c["desc"], body, ld, depth))


for lang in ("en", "bn"):
    build_home(lang)
    for g in GUIDES:
        build_guide(lang, g)
print("built", 2 * (1 + len(GUIDES)), "pages")
