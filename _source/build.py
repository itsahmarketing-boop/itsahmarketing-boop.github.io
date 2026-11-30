#!/usr/bin/env python3
"""AH Marketing Agency — মাল্টি-পেজ সাইট জেনারেটর।
চালান: python3 build.py  → out/ ফোল্ডারে পুরো সাইট তৈরি হবে।
লেখা বা দাম বদলাতে নিচের তালিকাগুলো (SERVICES, PLANS, FAQ ...) বদলান।"""
import os, shutil, html, json

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT, SRC = os.path.join(ROOT, "out"), os.path.join(ROOT, "src")
SITE = "https://www.itsahmarketing.com"
PHONE, TEL = "+880 1644-396203", "+8801644396203"
WA = "https://wa.me/8801644396203"
EMAIL = "itsahmarketing@gmail.com"
FB = "https://www.facebook.com/itisahmarketing"
YT = "https://www.youtube.com/channel/UC0poQdKvEh8jRjeVHDTuGUg"
ADDR = "খ-৮১/৪, তালেরটেক, খিলক্ষেত, ঢাকা ১২২৯"
NEWS = "https://news.itsahmarketing.com/"
e = html.escape
def wa(msg): return WA + "?text=" + __import__("urllib.parse").parse.quote(msg)

NAV = [("/services/", "সার্ভিস", "services"), ("/pricing.html", "প্যাকেজ", "pricing"), ("/about.html", "আমাদের সম্পর্কে", "about"),
       ("/news.html", "টিপস", "tips"), ("/faq.html", "প্রশ্নোত্তর", "faq"), ("/contact.html", "যোগাযোগ", "contact")]

# ---------- সার্ভিস (লেখা আপনার আগের সাইট থেকে) ----------
SERVICES = [
 dict(slug="meta-ads", name="মেটা অ্যাড ও লিড", from_="৳৬,০০০ থেকে",
  short="শুধু বুস্ট বাটন চেপে টাকা নষ্ট না করে, যারা আসলে কিনবে তাদের কাছে বিজ্ঞাপন পৌঁছাই।",
  does=["কাকে দেখাবেন আর কত বাজেট, প্ল্যান করে দিই","পিক্সেল বসিয়ে দেখি কোন অ্যাডে অর্ডার এলো","যারা দেখেছে কিন্তু কেনেনি, তাদের আবার দেখাই (রিটার্গেটিং)","অ্যাড চালুর আগে লেখা আর ডিজাইন আপনাকে দেখাই","প্রতি সপ্তাহে রিপোর্ট"],
  note="বিজ্ঞাপনের বাজেট আমাদের দামের বাইরে, সেটা সরাসরি ফেসবুক (মেটা)-তে যায়।",
  price="৩০ দিনের অ্যাড ক্যাম্পেইন (সেটআপ ও দেখাশোনা) ৳৬,০০০ থেকে। Growth আর Pro প্যাকেজে অ্যাড চালানো আছে।"),
 dict(slug="social-media", name="সোশ্যাল মিডিয়া ম্যানেজমেন্ট", from_="মাসে ৳৭,৫০০ থেকে",
  short="পেজে নিয়মিত এমন পোস্ট, যেগুলো মানুষ পড়ে, কমেন্ট করে, শেয়ার করে।",
  does=["পুরো মাসের পোস্ট আগেই প্ল্যান করা","বাংলা আর ইংলিশ দুই ভাষাতেই","পেজের কভার, বায়ো, সেটিংস ঠিকঠাক","কমেন্ট ও মেসেজের রিপ্লাই, অফিস সময়ে (Growth ও Pro প্যাকেজে)","পোস্ট যাওয়ার আগে আপনি দেখে ওকে করবেন"],
  note="কোন প্যাকেজে মাসে কয়টা পোস্ট আর রিল, দামের পাতায় দেখুন।",
  price="Starter মাসে ৳৭,৫০০, Growth ৳১৪,৫০০, Pro ৳২৪,৫০০।"),
 dict(slug="website", name="ওয়েবসাইট ও অনলাইন শপ", from_="৳২০,০০০ থেকে",
  short="নিজের ওয়েবসাইট, যেখানে কাস্টমার নিজেই অর্ডার করতে পারে। বিকাশ পেমেন্ট আর কুরিয়ার সব জোড়া থাকে।",
  does=["মোবাইলে সুন্দর দেখায়","গুগলে খুঁজলে যেন পাওয়া যায়","বিকাশ পেমেন্ট আর কুরিয়ার জোড়া","অফার বা অ্যাডের জন্য আলাদা ল্যান্ডিং পেজ","নিজে চালানো শিখিয়ে দিই"],
  note="Pro প্যাকেজে ওয়েবসাইট বা ল্যান্ডিং পেজ দেখাশোনা আছে।",
  price="বিজনেস ওয়েবসাইট ৳২০,০০০ থেকে। বড় কাজ হলে লিখিত কোটেশন দিই।"),
 dict(slug="branding", name="লোগো ও ব্র্যান্ডিং", from_="৳৫,০০০ থেকে",
  short="লোগো, রঙ, ফন্ট সব মিলিয়ে ফেসবুক পেজ থেকে ভিজিটিং কার্ড পর্যন্ত সব জায়গায় একই চেহারা।",
  does=["কয়েকটা অপশন থেকে বেছে নেবেন","লেটারহেড, কার্ড, স্ট্যান্ডি","ফেসবুক কভার আর প্রোফাইল ছবি","সব মূল ফাইল আপনাকে দিয়ে দিই"],
  note="",
  price="লোগো ও ব্র্যান্ড কিট (লোগো, রঙ, ফন্ট, কভার) ৳৫,০০০ থেকে।"),
 dict(slug="video-reels", name="ভিডিও ও রিল", from_="৮টা ৳৮,০০০ থেকে",
  short="এখন রিল আর শর্ট ভিডিওই সবচেয়ে বেশি মানুষের কাছে যায়। বাংলা ভয়েসসহ বানিয়ে দিই।",
  does=["রিল ও শর্টস","প্রোডাক্ট আর ইভেন্টের প্রোমো","স্ক্রিপ্ট, এডিট, বাংলা ভয়েস"],
  note="Growth প্যাকেজে মাসে ৪টা আর Pro প্যাকেজে ৮টা রিল আছে।",
  price="৮টা রিলের প্যাক ৳৮,০০০ থেকে।"),
 dict(slug="automation", name="অটোমেশন ও আইটি", from_="কাজ দেখে দাম",
  short="রোজ একই কাজ হাতে করার দরকার নেই। পোস্ট শিডিউল আর হোয়াটসঅ্যাপ অটো-রিপ্লাই সেট করে দিই।",
  does=["পোস্ট শিডিউল","হোয়াটসঅ্যাপ অটো-রিপ্লাই","দাম, ঠিকানা, ডেলিভারির মতো প্রশ্নের উত্তর আগে থেকে সেট করা","কিছু আটকালে আমরা আছি"],
  note="",
  price="কী লাগবে শুনে লিখিত কোটেশন দিই।"),
]

# ---------- দাম (আগের সাইট থেকে, মুদ্রা বদলানো যায়) ----------
PLANS = [("Starter","নতুন পেজ, নিয়মিত উপস্থিতি",0,False,["ফেসবুক পেজ","মাসে ১২টা পোস্ট, ডিজাইন ও ক্যাপশনসহ","পেজ সেটআপ ও অপটিমাইজেশন","মাস শেষে রিপোর্ট"]),
         ("Growth","বিক্রি বাড়াতে চান যারা",1,True,["ফেসবুক + ইনস্টাগ্রাম","মাসে ২০টা পোস্ট, এর মধ্যে ৪টা রিল","মেটা অ্যাড চালানো ও দেখাশোনা","পিক্সেল ও কনভার্সন ট্র্যাকিং","কমেন্ট ও মেসেজের রিপ্লাই (অফিস সময়ে)","প্রতি সপ্তাহে রিপোর্ট"]),
         ("Pro","পুরো মার্কেটিং আমাদের হাতে",2,False,["৪টা প্ল্যাটফর্ম পর্যন্ত (ফেসবুক, ইনস্টাগ্রাম, ইউটিউব, টিকটক বা লিংকডইন)","মাসে ৩০টা পোস্ট, এর মধ্যে ৮টা রিল, বাংলা ভয়েসসহ","অ্যাড ক্যাম্পেইন ও রিটার্গেটিং","ওয়েবসাইট বা ল্যান্ডিং পেজ দেখাশোনা","প্রতি মাসে স্ট্র্যাটেজি মিটিং","আগে সাপোর্ট"])]
BDT = ["৳৭,৫০০","৳১৪,৫০০","৳২৪,৫০০","৳৫,০০০","৳২০,০০০","৳৬,০০০","৳৮,০০০"]
ONCE = [("লোগো ও ব্র্যান্ড কিট","লোগো, রঙ, ফন্ট, কভার",3),("বিজনেস ওয়েবসাইট","মোবাইল-ফ্রেন্ডলি, গুগলে লিস্টিং",4),("৩০ দিনের অ্যাড ক্যাম্পেইন","সেটআপ ও দেখাশোনা",5),("৮টা রিলের প্যাক","স্ক্রিপ্ট, এডিট, বাংলা ভয়েস",6)]
CURS = [("BDT","৳ টাকা (বাংলাদেশ)"),("USD","$ ডলার (USD)"),("GBP","£ পাউন্ড (UK)"),("EUR","€ ইউরো"),("CAD","$ কানাডিয়ান ডলার"),("AUD","$ অস্ট্রেলিয়ান ডলার"),("AED","দিরহাম (UAE)"),("SAR","রিয়াল (সৌদি)")]

WHY_INTRO = ["অনেকে এজেন্সিকে টাকা দেওয়ার পর আর বুঝতেই পারেন না কী কাজ হলো, টাকা কোথায় গেল। আমরা শুরুতেই লিখে দিই কী করব, কত লাগবে, কবে শেষ হবে। তারপর প্রতিটা ধাপ আপনাকে জানিয়ে করি।"]
PROMISE = [("যা বলি, তা-ই করি","ভুয়া রিভিউ, বানানো অফার বা বাড়িয়ে বলা বিজ্ঞাপন বানাই না। ইসলামী মূল্যবোধের সাথে যায় না এমন কাজও নিই না।"),
           ("সব কিছু লিখিত","কী কাজ, কত খরচ, কত দিন, সব শুরুতেই লেখা থাকে। কোনো লুকানো খরচ নেই।"),
           ("হিসাব পরিষ্কার","কত টাকা খরচ হলো, কয়টা মেসেজ বা অর্ডার এলো, রিপোর্টে নিজেই দেখবেন।"),
           ("এক টিমেই সব","ডিজাইন, অ্যাড, ওয়েবসাইট, ভিডিও সব এক জায়গায়। আলাদা আলাদা লোক ধরতে হবে না।")]
STEPS = [("কথা বলি","আপনার ব্যবসা আর কাস্টমার সম্পর্কে জানি। এর জন্য কোনো টাকা লাগে না।"),
         ("কোটেশন পাঠাই","কী করব, কত খরচ, কত দিন লাগবে, লিখে পাঠাই।"),
         ("কাজ করি, আপনি দেখেন","ডিজাইন বা কনটেন্ট আপনি ওকে করলেই ফাইনাল।"),
         ("রেজাল্ট দেখাই","কাজ চালু হলে রিপোর্ট দিই, যেটা কাজ করছে না সেটা বদলাই।")]
FAQ = [("আপনারা কী কী কাজ করেন?","ফেসবুক পেজ চালানো, ফেসবুক-ইনস্টাগ্রামে অ্যাড, ওয়েবসাইট ও অনলাইন শপ বানানো, লোগো ও ব্র্যান্ডিং, রিল-ভিডিও, আর অটো-পোস্টিংয়ের মতো অটোমেশন।"),
       ("\"হালাল মার্কেটিং\" মানে কী?","সহজ কথায়: মিথ্যা বলে বিক্রি করাই না। ভুয়া রিভিউ, বানানো অফার, কিংবা ইসলামী মূল্যবোধের সাথে যায় না এমন কিছুর প্রচার আমরা করি না।"),
       ("অফিস কোথায়? কীভাবে যোগাযোগ করব?",f"অফিস: {ADDR}। ফোন ও হোয়াটসঅ্যাপ: {PHONE}। ফেসবুক: facebook.com/itisahmarketing।"),
       ("ঢাকার বাইরে থেকে কাজ করানো যাবে?","যাবে। মিটিং, ফাইল দেওয়া-নেওয়া, পেমেন্ট সবই অনলাইনে হয়।"),
       ("কাজ শুরুর আগে খরচ জানতে পারব?","অবশ্যই। কী লাগবে জেনে আমরা লিখিত কোটেশন পাঠাই। সেটা দেখে তারপর সিদ্ধান্ত নেবেন।"),
       ("বিজ্ঞাপনের টাকা কি প্যাকেজের মধ্যে?","না। বিজ্ঞাপনের বাজেট প্যাকেজের দামের বাইরে, সেটা সরাসরি ফেসবুক (মেটা)-তে যায়।"),
       ("কোনো ছাড় আছে?","৩ মাস একসাথে নিলে ১০% ছাড়। Growth ও Pro-তে প্রথম মাসে পেজ সেটআপ ফ্রি।"),
       ("মাঝপথে প্যাকেজ বদলানো বা বন্ধ করা যায়?","যায়। মাসে মাসে নিন, যখন খুশি বদলান বা বন্ধ করুন।"),
       ("পোস্ট যাওয়ার আগে আমি দেখতে পাব?","হ্যাঁ। ডিজাইন বা কনটেন্ট আপনি ওকে করলেই ফাইনাল।")]

WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.4-.3z"/></svg>'
FB_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8h3V4h-3c-2.8 0-4 1.7-4 4.3V10H7v4h3v8h4v-8h3l1-4h-4V8.6c0-.4.3-.6.7-.6z"/></svg>'
YT_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12 31 31 0 0 0 1 16.8a3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1A31 31 0 0 0 23.5 12a31 31 0 0 0-.5-4.8zM9.7 15.1V8.9L15.5 12z"/></svg>'
BRAND = '<a class="brand" href="/"><img src="/logo.svg" alt="" width="40" height="40"><span>এ এইচ মার্কেটিং<small>AH Marketing Agency</small></span></a>'

def page(path, key, title, desc, body, head_extra="", noindex=False):
    url = SITE + "/" + path.replace("index.html", "")
    nav = "".join(f'<a href="{h}"{" class=on aria-current=page" if k==key else ""}>{t}</a>' for h,t,k in NAV)
    svc = "".join(f'<li><a href="/services/{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)
    doc = f'''<!doctype html>
<html lang="bn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'}
<link rel="alternate" hreflang="bn" href="{url}"><link rel="alternate" hreflang="en" href="{SITE}/en/">
<meta property="og:type" content="website"><meta property="og:site_name" content="AH Marketing Agency"><meta property="og:locale" content="bn_BD">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anek+Bangla:wght@500;600;700;800&family=Hind+Siliguri:wght@400;600&family=Poppins:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v=3">
{head_extra}
</head>
<body>
<header class="hdr"><div class="wrap">
{BRAND}
<button class="burger" aria-label="মেনু খুলুন" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
<nav class="nav" id="menu" aria-label="মূল মেনু">{nav}<a class="en" href="/en/" lang="en">English</a><a class="btn btn-p" href="{WA}" target="_blank" rel="noopener">মেসেজ দিন</a></nav>
</div></header>
<main>
{body}
</main>
<footer class="ftr"><div class="wrap">
<p class="big">ফোন / হোয়াটসঅ্যাপ: <a href="tel:{TEL}">{PHONE}</a></p>
<div class="cols">
<div>{BRAND}<p style="margin-top:14px">অফিস: {ADDR}</p>
<div class="soc"><a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{FB_SVG}</a><a href="{YT}" target="_blank" rel="noopener" aria-label="YouTube">{YT_SVG}</a><a href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_SVG}</a></div></div>
<div><h4>সার্ভিস</h4><ul>{svc}</ul></div>
<div><h4>আরও</h4><ul><li><a href="/about.html">আমাদের সম্পর্কে</a></li><li><a href="/pricing.html">প্যাকেজ ও দাম</a></li><li><a href="/news.html">টিপস</a></li><li><a href="/faq.html">প্রশ্নোত্তর</a></li><li><a href="{NEWS}" target="_blank" rel="noopener">AH Marketing News</a></li></ul></div>
<div><h4>যোগাযোগ</h4><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{FB}" target="_blank" rel="noopener">facebook.com/itisahmarketing</a></li></ul></div>
</div>
<div class="bot"><span>© <span id="yr">২০২৬</span> এ এইচ মার্কেটিং এজেন্সি</span><span><a href="/privacy.html">প্রাইভেসি</a>&nbsp;&nbsp;<a href="/terms.html">শর্তাবলি</a>&nbsp;&nbsp;<a href="/en/" lang="en">English</a></span></div>
</div></footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp-এ মেসেজ দিন">{WA_SVG}</a>
<script src="/assets/main.js?v=3" defer></script>
</body>
</html>
'''
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(doc)
    return url

def phero(crumb, h1, lead):
    c = '<span>/</span>'.join(f'<a href="{h}">{t}</a>' if h else t for h,t in crumb)
    return f'<section class="phero"><div class="wrap"><div class="crumb">{c}</div><h1>{h1}</h1><p class="lead">{lead}</p></div></section>'

CONTACT_LINE = "হোয়াটসঅ্যাপে একটা মেসেজ দিন। কী করতে চান বলুন, আমরা খরচসহ একটা প্ল্যান পাঠিয়ে দেব। সাধারণত কয়েক ঘণ্টার মধ্যেই রিপ্লাই দিই।"
def ask(h="আপনার ব্যবসা নিয়ে কথা বলবেন?", p=CONTACT_LINE):
    return f'<section class="sec"><div class="wrap"><div class="ask"><div><h2>{h}</h2><p>{p}</p></div><div class="acts"><a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener">{WA_SVG}হোয়াটসঅ্যাপ</a><a class="btn btn-o" href="tel:{TEL}">কল করুন</a></div></div></div></section>'

def svc_list(): return '<div class="svc-list">' + "".join(f'<a class="svc" href="/services/{s["slug"]}.html"><h3>{s["name"]}</h3><p>{s["short"]}</p><span class="from">{s["from_"]}</span></a>' for s in SERVICES) + '</div>'
def steps(): return '<div class="steps">' + "".join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t,d in STEPS) + '</div>'
def faq_list(items): return '<div class="faq">' + "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in items) + '</div>'
def cur_select(): return '<div class="cur"><label for="cs">দাম দেখাচ্ছে:</label><select id="cs" class="curSel">' + "".join(f'<option value="{c}">{n}</option>' for c,n in CURS) + '</select></div>'
def plans():
    out = []
    for n,for_,pi,hot,feat in PLANS:
        out.append(f'<div class="plan{" hot" if hot else ""}">{"<span class=pop>সবচেয়ে জনপ্রিয়</span>" if hot else ""}<h3>{n}</h3><p class="for">{for_}</p><div class="amt" data-pi="{pi}">{BDT[pi]}</div><div class="per">প্রতি মাসে</div><ul>' + "".join(f"<li>{x}</li>" for x in feat) + f'</ul><a class="btn btn-p" href="{wa(f"আসসালামু আলাইকুম, আমি {n} প্যাকেজ নিয়ে জানতে চাই।")}" target="_blank" rel="noopener">এই প্যাকেজ নিন</a></div>')
    return '<div class="plans">' + "".join(out) + '</div>'
def offers(): return '<div class="offers"><span><b>৩ মাস একসাথে</b> নিলে ১০% ছাড়</span><span><b>Growth ও Pro</b>-তে প্রথম মাসে পেজ সেটআপ ফ্রি</span></div>'
def once(): return '<div class="once">' + "".join(f'<div><b>{a}</b><span>{b}</span><div class="p">শুরু <span data-pi="{i}">{BDT[i]}</span></div></div>' for a,b,i in ONCE) + '</div>'
def ld(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + '</script>'
ORG_REF = {"@type":"ProfessionalService","@id":SITE+"/#business","name":"AH Marketing Agency","url":SITE+"/"}

def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets"))
    for f in ("style.css", "main.js"): shutil.copy(os.path.join(SRC, f), os.path.join(OUT, "assets", f))
    urls = []

    # ---------- হোম (পুরনো /#services, /#pricing, /#contact লিংক যেন কাজ করে) ----------
    home = f'''
<section class="hero"><div class="wrap">
<div><h1>বিজ্ঞাপনে টাকা যাচ্ছে, <span class="line2">অর্ডার আসছে না?</span></h1>
<p class="lead">আপনার পেজ, বিজ্ঞাপন আর ওয়েবসাইট আমরা এমনভাবে সাজাই যাতে মানুষ শুধু দেখে চলে না যায়, মেসেজ দেয়, কেনে। কত টাকা খরচ হলো আর কী ফল এলো, পুরো হিসাব আপনার হাতে থাকবে।</p>
<div class="acts"><a class="btn btn-p" href="{WA}" target="_blank" rel="noopener">{WA_SVG}হোয়াটসঅ্যাপে মেসেজ দিন</a><a class="btn btn-o" href="/services/">কী কী করি দেখুন</a></div></div>
<div class="facts"><p>কাজের আগে লিখিত কোটেশন</p><p>কোনো লুকানো খরচ নেই</p><p>সপ্তাহের ৭ দিনই রিপ্লাই</p><p class="addr">অফিস: {ADDR}</p></div>
</div></section>
<section class="sec mist" id="services"><div class="wrap">
<div class="sec-head"><h2>আমরা যা করি</h2><p class="lead">একটা ব্যবসা অনলাইনে দাঁড় করাতে যা যা লাগে, সব এক টিমেই পাবেন। ডিজাইনের জন্য একজন, অ্যাডের জন্য আরেকজন খুঁজে বেড়াতে হবে না।</p></div>
{svc_list()}</div></section>
<section class="sec navy"><div class="wrap">
<div class="sec-head"><h2>আমাদের সাথে কেন কাজ করবেন</h2><p class="lead" style="color:#c3cde4">{WHY_INTRO[0]}</p></div>
<div class="promise">{"".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t,d in PROMISE)}</div></div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>কীভাবে কাজ হয়</h2><p></p></div>
{steps()}</div></section>
<section class="sec mist" id="pricing"><div class="wrap">
<div class="sec-head"><h2>প্যাকেজ ও দাম</h2><p class="lead">মাসে মাসে নিন, যখন খুশি বদলান বা বন্ধ করুন। কোনটা আপনার জন্য ঠিক বুঝতে না পারলে মেসেজ দিন, আমরা বলে দেব।</p></div>
{cur_select()}{plans()}{offers()}
<p style="margin-top:22px"><a href="/pricing.html">একবারের কাজের দাম দেখুন</a></p></div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>সর্বশেষ টিপস</h2><p class="lead"><a href="/news.html">সব টিপস দেখুন</a></p></div>
<div id="feed" data-limit="3"><p class="empty">লোড হচ্ছে…</p></div></div></section>
<div id="contact"></div>{ask()}'''
    home_ld = '<meta name="keywords" content="ডিজিটাল মার্কেটিং এজেন্সি ঢাকা, ফেসবুক মার্কেটিং, মেটা অ্যাড, ফেসবুক পেজ ম্যানেজমেন্ট, ওয়েবসাইট তৈরি, লোগো ডিজাইন, হালাল মার্কেটিং, digital marketing agency Dhaka, Facebook ads Bangladesh, AH Marketing">\n<script type="application/ld+json">' + open(os.path.join(SRC, "home-ld.json"), encoding="utf-8").read() + '</script>'
    urls.append(page("index.html", "home", "AH Marketing Agency | ফেসবুক মার্কেটিং, অ্যাড ও ওয়েবসাইট | খিলক্ষেত, ঢাকা",
        "ফেসবুক পেজ, মেটা অ্যাড, ওয়েবসাইট, লোগো আর ভিডিও। ছোট ও মাঝারি ব্যবসার জন্য এক টিমে। কাজের আগে লিখিত কোটেশন, প্রতি সপ্তাহে রিপোর্ট। অফিস খিলক্ষেত, ঢাকা।", home, home_ld))

    # ---------- সার্ভিস ----------
    body = phero([("/", "হোম"), (None, "সার্ভিস")], "আমরা যা করি", "একটা ব্যবসা অনলাইনে দাঁড় করাতে যা যা লাগে, সব এক টিমেই পাবেন। ডিজাইনের জন্য একজন, অ্যাডের জন্য আরেকজন খুঁজে বেড়াতে হবে না।") + \
        f'<section class="sec tight"><div class="wrap">{svc_list()}</div></section>' + ask()
    urls.append(page("services/index.html", "services", "সার্ভিস | AH Marketing Agency", "মেটা অ্যাড, সোশ্যাল মিডিয়া ম্যানেজমেন্ট, ওয়েবসাইট ও অনলাইন শপ, লোগো ও ব্র্যান্ডিং, ভিডিও ও রিল, অটোমেশন।", body))

    for s in SERVICES:
        others = "".join(f'<a href="/services/{o["slug"]}.html">{o["name"]}</a>' for o in SERVICES if o is not s)
        note = f'<p class="aside-note">{s["note"]}</p>' if s["note"] else ""
        body = phero([("/", "হোম"), ("/services/", "সার্ভিস"), (None, s["name"])], s["name"], s["short"]) + f'''
<section class="sec tight"><div class="wrap detail">
<div class="prose">
<h2>কী কী করি</h2><ul>{"".join(f"<li>{x}</li>" for x in s["does"])}</ul>{note}
<h2>কীভাবে কাজ হয়</h2>{steps()}
</div>
<aside><div class="price-box"><h3>খরচ</h3><p>{s["price"]}</p>
<a class="btn btn-p" href="{wa(f"আসসালামু আলাইকুম, {s['name']} নিয়ে জানতে চাই।")}" target="_blank" rel="noopener">হোয়াটসঅ্যাপে জিজ্ঞেস করুন</a>
<a class="btn btn-o" href="/pricing.html">সব প্যাকেজ</a></div>
<div class="other"><h3>আরও যা করি</h3>{others}</div></aside>
</div></section>''' + ask()
        svc_ld = ld({"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["short"], "provider": ORG_REF, "areaServed": "BD"})
        urls.append(page(f'services/{s["slug"]}.html', "services", f'{s["name"]} | AH Marketing Agency', s["short"], body, svc_ld))

    # ---------- দাম ----------
    body = phero([("/", "হোম"), (None, "দাম")], "প্যাকেজ ও দাম", "মাসে মাসে নিন, যখন খুশি বদলান বা বন্ধ করুন। কোনটা আপনার জন্য ঠিক বুঝতে না পারলে মেসেজ দিন, আমরা বলে দেব।") + f'''
<section class="sec tight"><div class="wrap">{cur_select()}{plans()}{offers()}</div></section>
<section class="sec mist"><div class="wrap"><div class="sec-head"><h2>একবারের কাজ</h2><p></p></div>{once()}
<p class="aside-note">বিজ্ঞাপনের বাজেট প্যাকেজের দামের বাইরে, সেটা সরাসরি ফেসবুক (মেটা)-তে যায়। বড় বা আলাদা ধরনের কাজের জন্য লিখিত কোটেশন দিই।</p></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>দাম নিয়ে প্রশ্ন</h2><p></p></div>{faq_list([FAQ[5], FAQ[6], FAQ[7], FAQ[4]])}</div></section>''' + ask()
    urls.append(page("pricing.html", "pricing", "প্যাকেজ ও দাম | AH Marketing Agency", "Starter ৳৭,৫০০, Growth ৳১৪,৫০০, Pro ৳২৪,৫০০ প্রতি মাসে। লোগো, ওয়েবসাইট, অ্যাড ক্যাম্পেইন আর রিল প্যাক আলাদাভাবেও নেওয়া যায়।", body))

    # ---------- আমাদের সম্পর্কে ----------
    body = phero([("/", "হোম"), (None, "আমাদের সম্পর্কে")], "আমাদের সাথে কেন কাজ করবেন", WHY_INTRO[0]) + f'''
<section class="sec tight"><div class="wrap detail"><div class="prose">
<h2>হালাল মার্কেটিং</h2>
<p>সহজ কথায়: মিথ্যা বলে বিক্রি করাই না। ভুয়া রিভিউ, বানানো অফার, কিংবা ইসলামী মূল্যবোধের সাথে যায় না এমন কিছুর প্রচার আমরা করি না।</p>
<h2>অফিস</h2>
<p>{ADDR}। ঢাকার বাইরে থেকেও কাজ করানো যায়। মিটিং, ফাইল দেওয়া-নেওয়া, পেমেন্ট সবই অনলাইনে হয়।</p>
</div><aside><div class="price-box"><h3>অফিসে আসবেন?</h3><p>আসার আগে একবার ফোন দিয়ে আসুন।</p><a class="btn btn-p" href="tel:{TEL}">কল করুন</a><a class="btn btn-o" href="{WA}" target="_blank" rel="noopener">হোয়াটসঅ্যাপ</a></div></aside></div></section>
<section class="sec navy"><div class="wrap"><div class="promise">{"".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t,d in PROMISE)}</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>কীভাবে কাজ হয়</h2><p></p></div>{steps()}</div></section>''' + ask()
    urls.append(page("about.html", "about", "আমাদের সম্পর্কে | AH Marketing Agency", "কী করব, কত লাগবে, কবে শেষ হবে, শুরুতেই লিখে দিই। ভুয়া রিভিউ বা বানানো অফার নেই। অফিস খিলক্ষেত, ঢাকা।", body))

    # ---------- টিপস (ফাইলের নাম news.html রাখা হয়েছে, যাতে পুরনো শেয়ার-করা লিংক আর অটোমেশন অ্যাপ ঠিক থাকে) ----------
    body = phero([("/", "হোম"), (None, "টিপস")], "টিপস", "ডিজিটাল মার্কেটিং, সোশ্যাল মিডিয়া আর ব্যবসার টিপস: প্রতিদিন") + \
        f'<section class="sec tight"><div class="wrap"><div class="chips" id="chips"></div><div id="feed"><p class="empty">লোড হচ্ছে…</p></div><p class="muted" style="margin-top:48px">দেশ-বিদেশের খবর: <a href="{NEWS}" target="_blank" rel="noopener">AH Marketing News</a></p></div></section>' + \
        ask()
    urls.append(page("news.html", "tips", "মার্কেটিং টিপস | AH Marketing Agency", "ডিজিটাল মার্কেটিং, সোশ্যাল মিডিয়া আর ব্যবসার টিপস, প্রতিদিন।", body))

    # ---------- প্রশ্ন-উত্তর ----------
    faq_ld = ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]})
    body = phero([("/", "হোম"), (None, "প্রশ্ন-উত্তর")], "অনেকে যা জানতে চান", "এখানে না পেলে হোয়াটসঅ্যাপে জিজ্ঞেস করুন।") + \
        f'<section class="sec tight"><div class="wrap">{faq_list(FAQ)}</div></section>' + ask()
    urls.append(page("faq.html", "faq", "প্রশ্ন-উত্তর | AH Marketing Agency", "আমরা কী করি, হালাল মার্কেটিং মানে কী, ঢাকার বাইরে থেকে কাজ, দাম আর পেমেন্ট নিয়ে প্রশ্নের উত্তর।", body, faq_ld))

    # ---------- যোগাযোগ ----------
    opts = "".join(f'<option>{s["name"]}</option>' for s in SERVICES) + "".join(f'<option>{n} প্যাকেজ</option>' for n, *_ in PLANS)
    smap = json.dumps({x["slug"]: x["name"] for x in SERVICES}, ensure_ascii=False)
    body = phero([("/", "হোম"), (None, "যোগাযোগ")], "আপনার ব্যবসা নিয়ে কথা বলবেন?", CONTACT_LINE) + f'''
<section class="sec tight"><div class="wrap contact">
<form id="waform"><div class="row"><div><label for="name">আপনার নাম</label><input id="name" name="name" required autocomplete="name"></div><div><label for="phone">ফোন নম্বর</label><input id="phone" name="phone" type="tel" inputmode="tel" autocomplete="tel"></div></div>
<label for="biz">ব্যবসার নাম বা পেজের লিংক</label><input id="biz" name="biz">
<label for="service">কী নিয়ে কথা বলতে চান?</label><select id="service" name="service"><option>এখনো ঠিক করিনি</option>{opts}</select>
<label for="msg">মেসেজ</label><textarea id="msg" name="msg" rows="4"></textarea>
<button class="btn btn-wa" type="submit" style="margin-top:20px">{WA_SVG}হোয়াটসঅ্যাপে পাঠান</button>
<p class="muted" style="font-size:15px;margin-top:12px">হোয়াটসঅ্যাপ খুলবে, মেসেজটা লেখা থাকবে।</p></form>
<div><ul class="direct">
<li><small>ফোন / হোয়াটসঅ্যাপ</small><a href="tel:{TEL}">{PHONE}</a></li>
<li><small>ইমেইল</small><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><small>ফেসবুক</small><a href="{FB}" target="_blank" rel="noopener">facebook.com/itisahmarketing</a></li>
<li><small>অফিস</small><b>{ADDR}</b></li></ul>
<iframe class="map" title="অফিসের ম্যাপ: তালেরটেক, খিলক্ষেত" loading="lazy" src="https://www.google.com/maps?q=Taler+Tek,+Khilkhet,+Dhaka+1229&output=embed"></iframe></div>
</div></section>
<script>(function(){{var q=new URLSearchParams(location.search),s=document.getElementById("service"),m={smap};var v=q.get("plan")?q.get("plan")+" প্যাকেজ":m[q.get("service")];if(v)s.value=v;}})();</script>'''
    urls.append(page("contact.html", "contact", "যোগাযোগ | AH Marketing Agency", f"ফোন ও WhatsApp {PHONE}, ইমেইল {EMAIL}। অফিস {ADDR}।", body))

    # ---------- 404 ----------
    page("404.html", "", "পেজটি পাওয়া যায়নি | AH Marketing", "", phero([("/", "হোম")], "পেজটি পাওয়া যায়নি", "আপনি যে লিংকে এসেছেন সেটি নেই বা সরানো হয়েছে।") +
         '<section class="sec tight"><div class="wrap" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-p" href="/">হোমপেজ</a><a class="btn btn-o" href="/services/">সার্ভিস</a><a class="btn btn-o" href="/news.html">টিপস</a></div></section>', noindex=True)

    # ---------- সাইটম্যাপ ----------
    # sitemap.xml ফাইলটা নিউজ-অটোমেশন অ্যাপ বদলে দেয়, তাই মূল সাইটের জন্য আলাদা ফাইল।
    extra = [SITE + "/en/", SITE + "/privacy.html", SITE + "/terms.html"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls + extra) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap-site.xml"), "w", encoding="utf-8").write(sm)
    print("built", len(urls), "pages")

if __name__ == "__main__": build()
