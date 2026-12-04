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
:root{--bg:#fbfaff;--card:#fff;--ink:#1b1736;--muted:#5d5878;--line:#e7e3f5;--brand:#6b4cf5;--brand2:#ff5f93;--soft:#f1edff;--tip:#fff7e6;--tipline:#f3d9a4}
@media (prefers-color-scheme:dark){:root{--bg:#0f0d1c;--card:#191630;--ink:#ecebf7;--muted:#a9a5c4;--line:#2c2850;--brand:#9d86ff;--brand2:#ff7fa8;--soft:#221d42;--tip:#2a2314;--tipline:#5a4724}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans Bengali","Noto Sans",sans-serif}
:lang(bn) body,body:lang(bn){line-height:1.8}
a{color:var(--brand)}img{max-width:100%;height:auto}
.wrap{max-width:1040px;margin:0 auto;padding:0 16px}.narrow{max-width:720px}
header{border-bottom:1px solid var(--line);background:var(--card)}
header .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:60px}
.wm{display:flex;align-items:center;gap:10px;font-weight:800;font-size:20px;color:var(--ink);text-decoration:none}
.wm img{width:32px;height:32px;border-radius:8px}
.lang{font-size:15px;font-weight:600;text-decoration:none;border:1px solid var(--line);padding:6px 12px;border-radius:99px;color:var(--ink)}
.btn{display:inline-flex;align-items:center;gap:10px;background:linear-gradient(135deg,var(--brand),var(--brand2));color:#fff;text-decoration:none;font-weight:700;padding:14px 22px;border-radius:14px;box-shadow:0 8px 24px -10px var(--brand)}
.btn svg{width:22px;height:22px;flex:none}
.btn small{display:block;font-weight:500;font-size:12px;opacity:.9;line-height:1.2}.btn b{display:block;line-height:1.2}
.hero{padding:48px 0 40px}
.hero .wrap{display:grid;grid-template-columns:1.2fr .8fr;gap:40px;align-items:center}
h1{font-size:clamp(30px,5vw,46px);line-height:1.15;margin:0 0 16px;letter-spacing:-.02em}
:lang(bn) h1{letter-spacing:0;line-height:1.3}
.lead{font-size:19px;color:var(--muted);margin:0 0 24px}
.tag{display:inline-block;background:var(--soft);color:var(--brand);font-weight:700;font-size:14px;padding:5px 12px;border-radius:99px;margin-bottom:14px}
.qrcard{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:20px;text-align:center;box-shadow:0 20px 50px -30px rgba(60,30,160,.5)}
.qrcard svg{width:100%;max-width:280px;display:block;margin:0 auto;border-radius:12px}
.qrcard p{margin:12px 0 0;font-size:15px;color:var(--muted)}
.pts{display:flex;flex-wrap:wrap;gap:8px 18px;margin:18px 0 0;padding:0;list-style:none;font-size:15px;color:var(--muted)}
.pts li::before{content:"✓ ";color:#1fae7a;font-weight:800}
section{padding:40px 0}
h2{font-size:clamp(24px,3.4vw,32px);line-height:1.25;margin:0 0 20px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px;text-decoration:none;color:var(--ink);display:block}
a.card:hover{border-color:var(--brand)}
.card .ico{font-size:30px}.card h3{margin:8px 0 6px;font-size:20px}.card p{margin:0;color:var(--muted);font-size:16px}
.card .more{display:inline-block;margin-top:12px;color:var(--brand);font-weight:700}
.shots{display:flex;gap:14px;overflow-x:auto;padding-bottom:8px;scroll-snap-type:x mandatory}
.shots img{width:200px;flex:none;border-radius:14px;scroll-snap-align:start;border:1px solid var(--line)}
details{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 18px;margin-bottom:10px}
summary{font-weight:700;cursor:pointer}details p{margin:10px 0 0;color:var(--muted)}
.crumb{font-size:14px;color:var(--muted);padding-top:20px}.crumb a{color:var(--muted)}
article h1{margin-top:12px}
ol.steps{counter-reset:s;list-style:none;padding:0;margin:0 0 24px}
ol.steps li{counter-increment:s;position:relative;padding:0 0 18px 52px}
ol.steps li::before{content:counter(s);position:absolute;left:0;top:0;width:36px;height:36px;border-radius:50%;background:var(--soft);color:var(--brand);font-weight:800;display:grid;place-items:center}
ol.steps b{display:block}
.tip{background:var(--tip);border:1px solid var(--tipline);border-radius:14px;padding:16px 18px;margin:24px 0}
.tip h2{font-size:19px;margin:0 0 6px}.tip ul{margin:0;padding-left:20px}
.fig{float:right;width:220px;margin:0 0 16px 24px;border-radius:16px;border:1px solid var(--line)}
.cta{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:24px;margin:32px 0;text-align:center;clear:both}
.cta h2{font-size:22px;margin:0 0 6px}.cta p{margin:0 0 16px;color:var(--muted)}
footer{border-top:1px solid var(--line);padding:28px 0 40px;font-size:15px;color:var(--muted)}
footer .wrap{display:flex;flex-wrap:wrap;gap:10px 24px;justify-content:space-between}
footer a{color:var(--muted)}
@media (max-width:760px){.hero .wrap{grid-template-columns:1fr;gap:28px}.grid3{grid-template-columns:1fr}.fig{float:none;display:block;margin:0 auto 20px;width:200px}.hero{padding-top:28px}}
"""

PLAY_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" d="M4.6 2.3c-.3.3-.5.8-.5 1.4v16.6c0 .6.2 1.1.5 1.4l9.3-9.7zM15.3 13.4l2.9 3-11 6.3c-.5.3-1 .3-1.4.1zM15.3 10.6 6.8 1.2c.4-.2.9-.2 1.4.1l10 5.7zM19.6 8l2.3 1.3c1.2.7 1.2 2.6 0 3.3L19.6 14l-3.2-3z"/></svg>'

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


def btn(t, src, root):
    return f'<a class="btn" href="{e(play(src))}" rel="noopener">{PLAY_ICON}<span><small>{e(t["get"])}</small><b>{e(t["gp"])}</b></span></a>'


def page(lang, slug, title, desc, body, ld, depth):
    t = T[lang]
    r = rel(lang, depth)  # path back to /qrify/
    other = url_for(t["other"], slug)
    alt_en, alt_bn = url_for("en", slug), url_for("bn", slug)
    home = r + ("bn/" if lang == "bn" else "")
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
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header><div class="wrap">
<a class="wm" href="{home}"><img src="{r}logo.png" alt="" width="32" height="32">QRify</a>
<a class="lang" href="{other}" hreflang="{t['other']}" lang="{t['other']}">{t['other_label']}</a>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<span>© 2026 {e(t['foot_made'])}</span>
<span><a href="{home}">{e(t['home'])}</a> · <a href="{r}../">{e(t['foot_dev'])}</a></span>
</div></footer>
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


def build_home(lang):
    t = T[lang]
    depth = 1 if lang == "bn" else 0
    r = rel(lang, depth)
    qr = QR_SVG.replace('href="logo.png"', f'href="{r}logo.png"').replace("<svg ", f'<svg role="img" aria-label="{e(t["qr_note"])}" ', 1)
    cards = "".join(
        f'<a class="card" href="{g["slug"]}/"><div class="ico">{g["ico"]}</div><h3>{e(g[lang]["card"][0])}</h3><p>{e(g[lang]["card"][1])}</p><span class="more">{e(t["read"])}</span></a>'
        for g in GUIDES)
    feats = "".join(f'<div class="card"><div class="ico">{i}</div><h3>{e(h)}</h3><p>{e(p)}</p></div>' for i, h, p in t["feats"])
    shots = "".join(f'<img src="{r}shots/s{i+1}.webp" alt="{e(a)}" width="540" height="960" loading="lazy" decoding="async">' for i, a in enumerate(t["shots_alt"]))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    pts = "".join(f"<li>{e(p)}</li>" for p in t["hero_pts"])
    body = f"""<section class="hero"><div class="wrap">
<div><span class="tag">{e(t['hero_tag'])}</span>
<h1>{e(t['hero_h1'])}</h1>
<p class="lead">{e(t['hero_lead'])}</p>
{btn(t, 'home_' + lang, r)}
<ul class="pts">{pts}</ul></div>
<div class="qrcard">{qr}<p>{e(t['qr_note'])}</p></div>
</div></section>
<section><div class="wrap"><h2>{e(t['guides_h'])}</h2><div class="grid3">{cards}</div></div></section>
<section><div class="wrap"><h2>{e(t['feat_h'])}</h2><div class="grid3">{feats}</div></div></section>
<section><div class="wrap"><h2>{e(t['shots_h'])}</h2><div class="shots">{shots}</div></div></section>
<section><div class="wrap narrow"><h2>{e(t['faq_h'])}</h2>{faq}
<div class="cta"><h2>{e(t['cta_h'])}</h2><p>{e(t['cta_p'])}</p>{btn(t, 'home_bottom_' + lang, r)}</div></div></section>"""
    ld = {"@context": "https://schema.org", "@graph": [
        app_ld(lang),
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]},
    ]}
    out = os.path.join(HERE, "bn" if lang == "bn" else "", "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8", newline="\n").write(page(lang, "", t["home_title"], t["home_desc"], body, ld, depth))


def build_guide(lang, g):
    t = T[lang]
    c = g[lang]
    depth = 2 if lang == "bn" else 1
    r = rel(lang, depth)
    home = r + ("bn/" if lang == "bn" else "")
    steps = "".join(f"<li><b>{e(h)}</b>{e(p)}</li>" for h, p in c["steps"])
    tips = "".join(f"<li>{e(x)}</li>" for x in c["tips"])
    others = "".join(
        f'<a class="card" href="../{o["slug"]}/"><div class="ico">{o["ico"]}</div><h3>{e(o[lang]["card"][0])}</h3><p>{e(o[lang]["card"][1])}</p></a>'
        for o in GUIDES if o is not g)
    body = f"""<article class="wrap narrow">
<nav class="crumb" aria-label="Breadcrumb"><a href="{home}">QRify</a> › {e(t['guides'])}</nav>
<h1>{e(c['h1'])}</h1>
<p class="lead">{e(c['intro'])}</p>
<img class="fig" src="{r}shots/{g['shot']}.webp" alt="{e(c['card'][0])} · QRify" width="540" height="960" loading="lazy" decoding="async">
<ol class="steps">{steps}</ol>
<div class="tip"><h2>{e(t['tips'])}</h2><ul>{tips}</ul></div>
<div class="cta"><h2>{e(t['cta_h'])}</h2><p>{e(t['cta_p'])}</p>{btn(t, g['slug'] + '_' + lang, r)}</div>
<h2>{e(t['more_h'])}</h2><div class="grid3" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr));margin-bottom:24px">{others}</div>
</article>"""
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
