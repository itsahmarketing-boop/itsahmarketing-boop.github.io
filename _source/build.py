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

NAV = [("/services/", "সার্ভিস", "services"), ("/pricing.html", "দাম", "pricing"), ("/about.html", "আমরা কারা", "about"),
       ("/news.html", "টিপস", "tips"), ("/faq.html", "প্রশ্ন-উত্তর", "faq"), ("/contact.html", "যোগাযোগ", "contact")]

# ---------- সার্ভিস ----------
SERVICES = [
 dict(slug="social-media", name="ফেসবুক পেজ চালানো", from_="মাসে ৳৭,৫০০ থেকে",
  short="মাসের শুরুতে পোস্টের প্ল্যান দিই। আপনি দেখে ঠিক বললে তবেই পোস্ট যায়। বাংলা আর ইংরেজি দুটোতেই।",
  h1="আপনার পেজ নিয়মিত চলবে, আপনাকে প্রতিদিন বসতে হবে না",
  intro="পেজে মাসের পর মাস পোস্ট না থাকলে মানুষ ভাবে দোকানটা বন্ধ। আমরা আপনার হয়ে নিয়মিত পোস্ট করি, পেজটা গুছিয়ে রাখি, আর মেসেজের উত্তর দিই।",
  does=["মাসের শুরুতে পুরো মাসের পোস্টের প্ল্যান","পোস্টের ডিজাইন আর ক্যাপশন, বাংলা ও ইংরেজিতে","পেজের কভার, প্রোফাইল ছবি, বায়ো আর বাটন ঠিক করা","ফেসবুকের সাথে ইনস্টাগ্রাম, ইউটিউব বা লিংকডইন (প্যাকেজ অনুযায়ী)","অফিস সময়ে কমেন্ট আর মেসেজের উত্তর (Growth ও Pro প্যাকেজে)","মাস বা সপ্তাহ শেষে রিপোর্ট"],
  who=["পেজ আছে, কিন্তু নিয়মিত পোস্ট করার সময় পান না","নতুন ব্যবসা শুরু করছেন, প্রথম দিন থেকেই পেজটা গোছানো চান","কয়েকটা প্ল্যাটফর্মে আছেন, কিন্তু সব জায়গায় আলাদা রকম দেখায়"],
  note="কোনো পোস্ট আপনার না দেখিয়ে যায় না। পছন্দ না হলে বদলে দিই।",
  price="Starter মাসে ৳৭,৫০০, Growth ৳১৪,৫০০, Pro ৳২৪,৫০০। কোনটায় কী আছে, দামের পাতায় দেখুন।"),
 dict(slug="meta-ads", name="ফেসবুক আর ইনস্টাগ্রামে অ্যাড", from_="৳৬,০০০ থেকে",
  short="ঠিক মানুষের কাছে অ্যাড পৌঁছাই। পিক্সেল বসাই, আর প্রতি সপ্তাহে টাকার হিসাব দিই।",
  h1="বুস্ট করে টাকা যাচ্ছে, অর্ডার আসছে না? আগে কারণটা খুঁজি",
  intro="বেশিরভাগ সময় সমস্যা থাকে তিন জায়গায়: অ্যাড ভুল মানুষের কাছে যাচ্ছে, পেজ দেখে ভরসা হচ্ছে না, নয়তো মেসেজের উত্তর দেরিতে যাচ্ছে। আমরা আগে দেখি কোনটা, তারপর অ্যাড চালাই।",
  does=["আপনার পণ্য আর ক্রেতা বুঝে অডিয়েন্স আর বাজেট ঠিক করা","মেটা পিক্সেল আর কনভার্সন ট্র্যাকিং বসানো","মেসেজ, লিড নাকি সরাসরি বিক্রি, লক্ষ্য অনুযায়ী ক্যাম্পেইন","অ্যাডের লেখা আর ছবি বা ভিডিও বানানো, আপনি দেখে ঠিক বললে চালু","যারা দেখেছে কিন্তু কেনেনি, তাদের আবার দেখানো (রিটার্গেটিং)","প্রতি সপ্তাহে রিপোর্ট: কত খরচ হলো, কয়টা মেসেজ আর অর্ডার এলো"],
  who=["নিজে বুস্ট করে দেখেছেন, ফল ভালো আসেনি","অনলাইন শপ, ক্লিনিক, ট্রেনিং সেন্টার বা সার্ভিস ব্যবসা","প্রতিটা টাকা কোথায় যাচ্ছে সেটা জানতে চান"],
  note="অ্যাডের বাজেট আমাদের দামের বাইরে। সেটা আপনার কার্ড থেকে সরাসরি মেটার কাছে যায়, আমাদের হাত দিয়ে যায় না।",
  price="৩০ দিনের অ্যাড ক্যাম্পেইন সেটআপ আর দেখাশোনা ৳৬,০০০ থেকে। Growth আর Pro প্যাকেজে অ্যাড চালানো ধরা আছে।"),
 dict(slug="website", name="ওয়েবসাইট আর অনলাইন শপ", from_="৳২০,০০০ থেকে",
  short="মোবাইলে ঠিকমতো খোলে এমন সাইট বা শপ। বিকাশ আর কুরিয়ার জোড়া থাকে, গুগলেও খুঁজে পাওয়া যায়।",
  h1="ফেসবুকের বাইরে আপনার নিজের একটা ঠিকানা",
  intro="ফেসবুক পেজ বন্ধ হয়ে যেতে পারে, নিয়ম বদলাতে পারে। নিজের ওয়েবসাইট থাকলে ক্রেতা সেখানে পণ্য দেখে অর্ডার দিতে পারে, আর গুগলে খুঁজলেও আপনাকে পায়।",
  does=["মোবাইলে দ্রুত আর ঠিকমতো খোলে এমন ডিজাইন","অনলাইন শপ: পণ্যের তালিকা, কার্ট, অর্ডার","বিকাশ পেমেন্ট আর কুরিয়ারের সাথে সংযোগ","গুগলে খুঁজে পাওয়ার প্রাথমিক কাজ (SEO)","নির্দিষ্ট অফার বা অ্যাডের জন্য আলাদা ল্যান্ডিং পেজ","নিজে পণ্য যোগ করা আর অর্ডার দেখা শিখিয়ে দিই"],
  who=["শুধু ফেসবুকের ওপর ভরসা করে থাকতে চান না","অর্ডার মেসেঞ্জারে আসে, হিসাব রাখতে কষ্ট হয়","সার্ভিস ব্যবসা, ক্লায়েন্টকে দেখানোর মতো একটা পেশাদার সাইট দরকার"],
  note="Pro প্যাকেজে ওয়েবসাইট বা ল্যান্ডিং পেজ দেখাশোনা ধরা আছে।",
  price="ব্যবসার ওয়েবসাইট ৳২০,০০০ থেকে। বড় শপ বা বিশেষ কিছু লাগলে কাজ দেখে লিখিত কোটেশন দিই।"),
 dict(slug="branding", name="লোগো আর ব্র্যান্ডিং", from_="৳৫,০০০ থেকে",
  short="লোগো, রং আর ফন্ট ঠিক করে দিই, যাতে পেজ থেকে ভিজিটিং কার্ড সব জায়গায় আপনাকে একই রকম দেখায়।",
  h1="একবার দেখলে মনে থাকে, এমন একটা চেহারা",
  intro="মানুষ নাম ভুলে যায়, চেহারা মনে রাখে। লোগো, রং আর লেখার ধরন একবার ঠিক হয়ে গেলে পেজ, প্যাকেট, ব্যানার সব জায়গায় আপনার ব্যবসাকে চেনা যায়।",
  does=["কয়েকটা আইডিয়া থেকে বাছাই করে লোগো","ব্যবসার রং আর ফন্ট ঠিক করা","ফেসবুক কভার আর প্রোফাইল ছবি","ভিজিটিং কার্ড, প্যাড, ব্যানারের প্রিন্ট ফাইল","কোথায় কোন লোগো বসবে, ছোট একটা গাইড"],
  who=["নতুন ব্যবসা, এখনো লোগো নেই","লোগো আছে, কিন্তু একেক জায়গায় একেক রকম","প্যাকেজিং বা প্রিন্টের কাজে যাচ্ছেন"],
  note="সব ফাইল আপনার, মূল (সোর্স) ফাইলসহ দিয়ে দিই।",
  price="লোগো আর ব্র্যান্ড কিট (লোগো, রং, ফন্ট, কভার) ৳৫,০০০ থেকে।"),
 dict(slug="video-reels", name="রিল আর ছোট ভিডিও", from_="৮টা ৳৮,০০০ থেকে",
  short="পণ্য দেখানো, অফার জানানো বা ছোট টিপস। বাংলা ভয়েসসহ রিল বানাই।",
  h1="রিলে মানুষ থামে। আপনার পণ্যটাও সেখানে থাকুক",
  intro="এখন বেশিরভাগ মানুষ ছবি না দেখে ভিডিও দেখে স্ক্রল থামায়। আমরা স্ক্রিপ্ট লিখি, এডিট করি, বাংলায় ভয়েস দিই। আপনাকে ক্যামেরার সামনে আসতেই হবে এমন না।",
  does=["ফেসবুক আর ইনস্টাগ্রাম রিল, ইউটিউব শর্টস","স্ক্রিপ্ট, এডিট আর বাংলা ভয়েস","পণ্য, অফার বা ইভেন্টের প্রোমো","আপনার লোগো আর রং দিয়ে বানানো টেমপ্লেট","ভিডিওতে লেখা (সাবটাইটেল)"],
  who=["পণ্যটা হাতে দেখালে ভালো বিক্রি হয়","রিল দিতে চান কিন্তু বানানোর সময় নেই","নতুন পণ্য, অফার বা ইভেন্ট আসছে"],
  note="Growth প্যাকেজে মাসে ৪টা, Pro প্যাকেজে ৮টা রিল (বাংলা ভয়েসসহ) ধরা আছে।",
  price="৮টা রিলের প্যাক (স্ক্রিপ্ট, এডিট, বাংলা ভয়েস) ৳৮,০০০ থেকে।"),
 dict(slug="automation", name="অটোমেশন আর আইটি", from_="কাজ দেখে দাম",
  short="আগে থেকে পোস্ট শিডিউল করা, WhatsApp-এ দাম আর ঠিকানার মতো প্রশ্নের অটো উত্তর।",
  h1="একই প্রশ্নের উত্তর দিনে পঞ্চাশবার দিতে হবে না",
  intro="\"দাম কত?\", \"ডেলিভারি কত দিনে?\", \"দোকান কোথায়?\" এই প্রশ্নগুলোর উত্তর ঠিক করে রাখা যায়। পোস্টও আগে থেকে সাজিয়ে রাখা যায়। তাহলে আপনি আসল কাজে সময় দিতে পারেন।",
  does=["কয়েকটা প্ল্যাটফর্মে একসাথে পোস্ট শিডিউল","WhatsApp Business-এ অটো উত্তর আর দ্রুত উত্তর","দাম, ঠিকানা, ডেলিভারির মতো প্রশ্নের তৈরি উত্তর","ছোট অফিসের আইটি সেটআপে সাহায্য"],
  who=["প্রতিদিন একই প্রশ্নের উত্তর দিতে দিতে ক্লান্ত","কয়েকটা পেজ বা প্ল্যাটফর্ম একসাথে চালান","রাতে বা ছুটির দিনেও ক্রেতা যেন উত্তর পায়"],
  note="কী অটো করা যায়, আগে বিনা পয়সায় কথা বলে ঠিক করি। তারপর লিখিত কোটেশন।",
  price="কাজের পরিমাণ দেখে লিখিত কোটেশন দিই।"),
]

# ---------- দাম (আগের সাইট থেকে, মুদ্রা বদলানো যায়) ----------
PLANS = [("Starter","নতুন পেজ, নিয়মিত উপস্থিতি",0,False,["ফেসবুক পেজ","মাসে ১২টা পোস্ট, ডিজাইন ও ক্যাপশনসহ","পেজ সেটআপ ও অপটিমাইজেশন","মাস শেষে রিপোর্ট"]),
         ("Growth","বিক্রি বাড়াতে চান যারা",1,True,["ফেসবুক + ইনস্টাগ্রাম","মাসে ২০টা পোস্ট, এর মধ্যে ৪টা রিল","মেটা অ্যাড চালানো ও দেখাশোনা","পিক্সেল ও কনভার্সন ট্র্যাকিং","কমেন্ট ও মেসেজের রিপ্লাই (অফিস সময়ে)","প্রতি সপ্তাহে রিপোর্ট"]),
         ("Pro","পুরো মার্কেটিং আমাদের হাতে",2,False,["৪টা প্ল্যাটফর্ম পর্যন্ত (ফেসবুক, ইনস্টাগ্রাম, ইউটিউব, টিকটক বা লিংকডইন)","মাসে ৩০টা পোস্ট, এর মধ্যে ৮টা রিল, বাংলা ভয়েসসহ","অ্যাড ক্যাম্পেইন ও রিটার্গেটিং","ওয়েবসাইট বা ল্যান্ডিং পেজ দেখাশোনা","প্রতি মাসে স্ট্র্যাটেজি মিটিং","আগে সাপোর্ট"])]
BDT = ["৳৭,৫০০","৳১৪,৫০০","৳২৪,৫০০","৳৫,০০০","৳২০,০০০","৳৬,০০০","৳৮,০০০"]
ONCE = [("লোগো ও ব্র্যান্ড কিট","লোগো, রঙ, ফন্ট, কভার",3),("বিজনেস ওয়েবসাইট","মোবাইল-ফ্রেন্ডলি, গুগলে লিস্টিং",4),("৩০ দিনের অ্যাড ক্যাম্পেইন","সেটআপ ও দেখাশোনা",5),("৮টা রিলের প্যাক","স্ক্রিপ্ট, এডিট, বাংলা ভয়েস",6)]
CURS = [("BDT","৳ টাকা (বাংলাদেশ)"),("USD","$ ডলার (USD)"),("GBP","£ পাউন্ড (UK)"),("EUR","€ ইউরো"),("CAD","$ কানাডিয়ান ডলার"),("AUD","$ অস্ট্রেলিয়ান ডলার"),("AED","দিরহাম (UAE)"),("SAR","রিয়াল (সৌদি)")]

PROMISE = [("মিথ্যা বলে বিক্রি করাই না","ভুয়া রিভিউ, বানানো অফার বা বাড়িয়ে বলা বিজ্ঞাপন আমরা বানাই না। ইসলামী মূল্যবোধের সাথে যায় না, এমন কিছুর প্রচারও করি না।"),
           ("খরচ আগেই লিখে দিই","কী কাজ হবে, কত টাকা, কত দিন লাগবে, সব কাজ শুরুর আগেই লিখিত। পরে হঠাৎ নতুন চার্জ যোগ হয় না।"),
           ("টাকার হিসাব আপনি দেখবেন","অ্যাডে কত গেল, কয়টা মেসেজ আর অর্ডার এলো, সব রিপোর্টে থাকে। কিছু কাজ না করলে সেটাও সোজাসুজি বলি।"),
           ("আপনি না বললে কিছু যায় না","প্রতিটা ডিজাইন, পোস্ট আর অ্যাড আগে আপনাকে দেখাই। আপনি ঠিক বললে তবেই প্রকাশ।")]
STEPS = [("আগে কথা","আপনার ব্যবসা, ক্রেতা আর এখনকার সমস্যাটা শুনি। এর জন্য কোনো টাকা লাগে না।"),
         ("লিখিত কোটেশন","কী করব, কত খরচ, কত দিন লাগবে, লিখে পাঠাই। দেখে তারপর সিদ্ধান্ত নেবেন।"),
         ("কাজ শুরু","সব কিছু আগে আপনাকে দেখাই, আপনি ঠিক বললে প্রকাশ করি।"),
         ("হিসাব আর বদল","রিপোর্ট দেখে যেটা কাজ করছে না, সেটা বদলাই।")]
FAQ = [("আপনারা কী কী কাজ করেন?","ফেসবুক পেজ চালানো, ফেসবুক-ইনস্টাগ্রামে অ্যাড, ওয়েবসাইট ও অনলাইন শপ বানানো, লোগো ও ব্র্যান্ডিং, রিল-ভিডিও, আর অটো-পোস্টিংয়ের মতো অটোমেশন।"),
       ("\"হালাল মার্কেটিং\" মানে কী?","সহজ কথায়: মিথ্যা বলে বিক্রি করাই না। ভুয়া রিভিউ, বানানো অফার, কিংবা ইসলামী মূল্যবোধের সাথে যায় না এমন কিছুর প্রচার আমরা করি না।"),
       ("অফিস কোথায়? কীভাবে যোগাযোগ করব?",f"অফিস: {ADDR}। ফোন ও হোয়াটসঅ্যাপ: {PHONE}। ফেসবুক: facebook.com/itisahmarketing।"),
       ("ঢাকার বাইরে থেকে কাজ করানো যাবে?","যাবে। মিটিং, ফাইল দেওয়া-নেওয়া, পেমেন্ট সবই অনলাইনে হয়। দেশের বাইরের ক্লায়েন্টদের সাথেও কাজ করি।"),
       ("কাজ শুরুর আগে খরচ জানতে পারব?","অবশ্যই। কী লাগবে জেনে আমরা লিখিত কোটেশন পাঠাই। সেটা দেখে তারপর সিদ্ধান্ত নেবেন।"),
       ("অ্যাডের টাকা কি প্যাকেজের মধ্যে ধরা?","না। অ্যাডের বাজেট প্যাকেজের দামের বাইরে, সেটা সরাসরি ফেসবুক (মেটা)-তে যায়।"),
       ("একসাথে কয়েক মাসের টাকা দিলে ছাড় আছে?","৩ মাস একসাথে নিলে ১০% ছাড়। Growth আর Pro প্যাকেজে প্রথম মাসে পেজ সেটআপ ফ্রি।"),
       ("মাঝপথে প্যাকেজ বদলানো বা বন্ধ করা যায়?","যায়। মাসে মাসে নিন, যখন খুশি বদলান বা বন্ধ করুন।"),
       ("পোস্ট যাওয়ার আগে আমি দেখতে পাব?","প্রতিটা পোস্ট আর অ্যাড আগে আপনাকে দেখাই। আপনি ঠিক বললে তবেই যায়।")]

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
<link rel="stylesheet" href="/assets/style.css?v=2">
{head_extra}
</head>
<body>
<header class="hdr"><div class="wrap">
{BRAND}
<button class="burger" aria-label="মেনু খুলুন" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
<nav class="nav" id="menu" aria-label="মূল মেনু">{nav}<a class="en" href="/en/" lang="en">English</a><a class="btn btn-p" href="{WA}" target="_blank" rel="noopener">WhatsApp করুন</a></nav>
</div></header>
<main>
{body}
</main>
<footer class="ftr"><div class="wrap">
<p class="big">কিছু জানার থাকলে সরাসরি ফোন বা WhatsApp করুন: <a href="tel:{TEL}">{PHONE}</a></p>
<div class="cols">
<div>{BRAND}<p style="margin-top:14px">অফিস খিলক্ষেতে। কাজ করি সারা দেশের আর দেশের বাইরের ক্লায়েন্টদের সাথে।</p>
<div class="soc"><a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{FB_SVG}</a><a href="{YT}" target="_blank" rel="noopener" aria-label="YouTube">{YT_SVG}</a><a href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_SVG}</a></div></div>
<div><h4>সার্ভিস</h4><ul>{svc}</ul></div>
<div><h4>আরও</h4><ul><li><a href="/about.html">আমরা কারা</a></li><li><a href="/pricing.html">প্যাকেজ ও দাম</a></li><li><a href="/news.html">মার্কেটিং টিপস</a></li><li><a href="/faq.html">প্রশ্ন-উত্তর</a></li><li><a href="{NEWS}" target="_blank" rel="noopener">AH Marketing News</a></li></ul></div>
<div><h4>ঠিকানা</h4><ul><li>{ADDR}</li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{FB}" target="_blank" rel="noopener">facebook.com/itisahmarketing</a></li></ul></div>
</div>
<div class="bot"><span>© <span id="yr">২০২৬</span> এ এইচ মার্কেটিং এজেন্সি</span><span><a href="/privacy.html">প্রাইভেসি</a>&nbsp;&nbsp;<a href="/terms.html">শর্তাবলি</a>&nbsp;&nbsp;<a href="/en/" lang="en">English</a></span></div>
</div></footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp-এ মেসেজ দিন">{WA_SVG}</a>
<script src="/assets/main.js?v=2" defer></script>
</body>
</html>
'''
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(doc)
    return url

def phero(crumb, h1, lead):
    c = '<span>/</span>'.join(f'<a href="{h}">{t}</a>' if h else t for h,t in crumb)
    return f'<section class="phero"><div class="wrap"><div class="crumb">{c}</div><h1>{h1}</h1><p class="lead">{lead}</p></div></section>'

def ask(h="আপনার পেজটা একবার দেখাবেন?", p="লিংক পাঠান। কোথায় সমস্যা মনে হচ্ছে, বিনা পয়সায় বলে দেব।"):
    return f'<section class="sec"><div class="wrap"><div class="ask"><div><h2>{h}</h2><p>{p}</p></div><div class="acts"><a class="btn btn-wa" href="{wa("আসসালামু আলাইকুম, আমার পেজটা একটু দেখবেন? লিংক: ")}" target="_blank" rel="noopener">{WA_SVG}WhatsApp-এ পাঠান</a><a class="btn btn-o" href="/contact.html">ফর্ম পূরণ করুন</a></div></div></div></section>'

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
    chat = f'''<div class="chat" aria-label="সাধারণ প্রশ্ন আর আমাদের উত্তর">
<div class="chat-top"><img src="/logo.svg" alt=""><div><b>এ এইচ মার্কেটিং</b><small>WhatsApp: {PHONE}</small></div></div>
<p class="bub them">ভাই, বুস্ট তো করি, মেসেজ আসে না কেন?</p>
<p class="bub us">বেশিরভাগ সময় অ্যাডটা ভুল মানুষের কাছে যায়। পেজের লিংকটা দিন, দেখে বলি।</p>
<p class="bub them">খরচ কেমন পড়বে?</p>
<p class="bub us">কী লাগবে বুঝে লিখিত কোটেশন পাঠাব। দেখে তারপর ঠিক করবেন।</p>
<p class="chat-note">এমন যেকোনো প্রশ্ন নিয়ে নির্দ্বিধায় মেসেজ দিন।</p></div>'''
    home = f'''
<section class="hero"><div class="wrap">
<div><h1>বিজ্ঞাপনে টাকা যাচ্ছে, <span class="line2">অর্ডার আসছে না?</span></h1>
<p class="lead">সমস্যাটা সাধারণত তিন জায়গার একটায় থাকে: পেজে, অ্যাডে, নয়তো মেসেজের উত্তরে। আমরা আগে খুঁজে বের করি কোনটা, তারপর ঠিক করি। কত টাকা খরচ হলো আর কয়টা অর্ডার এলো, সেটা প্রতি সপ্তাহে আপনাকে দেখাই।</p>
<div class="acts"><a class="btn btn-p" href="{WA}" target="_blank" rel="noopener">{WA_SVG}WhatsApp-এ কথা বলুন</a><a class="btn btn-o" href="/pricing.html">দাম দেখুন</a></div>
<p class="where">অফিস খিলক্ষেত, ঢাকায়। কাজ করি অনলাইনে, সারা দেশের আর দেশের বাইরের ক্লায়েন্টদের সাথে।</p></div>
{chat}
</div></section>
<section class="sec mist" id="services"><div class="wrap">
<div class="sec-head"><h2>কী কী করি</h2><p class="lead">যা দরকার শুধু সেটাই নিন। একটা নিলে আরেকটা নিতেই হবে, এমন কোনো শর্ত নেই।</p></div>
{svc_list()}</div></section>
<section class="sec navy"><div class="wrap">
<h2>চারটা কথা দিচ্ছি</h2>
<div class="promise">{"".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t,d in PROMISE)}</div>
<p class="sign">এ এইচ মার্কেটিং টিম, খিলক্ষেত</p></div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>কাজটা যেভাবে এগোয়</h2><p class="lead">প্রথম আলাপ থেকে প্রথম রিপোর্ট পর্যন্ত, প্রতিটা ধাপে আপনি জানবেন কী হচ্ছে।</p></div>
{steps()}</div></section>
<section class="sec mist" id="pricing"><div class="wrap">
<div class="sec-head"><h2>প্যাকেজ ও দাম</h2><p class="lead">মাসে মাসে নিন, যখন খুশি বদলান বা বন্ধ করুন। কোনটা আপনার জন্য ঠিক বুঝতে না পারলে মেসেজ দিন, আমরা বলে দেব।</p></div>
{cur_select()}{plans()}{offers()}
<p style="margin-top:22px"><a href="/pricing.html">একবারের কাজের দাম দেখুন</a></p></div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>প্রতিদিনের টিপস</h2><p class="lead">প্রতিদিন একটা করে কাজের কথা লিখি। ফেসবুক পেজে যা যায়, এখানেও তাই। <a href="/news.html">সব লেখা পড়ুন</a></p></div>
<div id="feed" data-limit="3"><p class="empty">লেখাগুলো আনা হচ্ছে…</p></div></div></section>
<div id="contact"></div>{ask()}'''
    home_ld = '<meta name="keywords" content="ডিজিটাল মার্কেটিং এজেন্সি ঢাকা, ফেসবুক মার্কেটিং, মেটা অ্যাড, ফেসবুক পেজ ম্যানেজমেন্ট, ওয়েবসাইট তৈরি, লোগো ডিজাইন, হালাল মার্কেটিং, digital marketing agency Dhaka, Facebook ads Bangladesh, AH Marketing">\n<script type="application/ld+json">' + open(os.path.join(SRC, "home-ld.json"), encoding="utf-8").read() + '</script>'
    urls.append(page("index.html", "home", "AH Marketing Agency | ফেসবুক মার্কেটিং, অ্যাড ও ওয়েবসাইট | খিলক্ষেত, ঢাকা",
        "ফেসবুক পেজ, মেটা অ্যাড, ওয়েবসাইট, লোগো আর ভিডিও। ছোট ও মাঝারি ব্যবসার জন্য। কাজের আগে লিখিত কোটেশন, প্রতি সপ্তাহে রিপোর্ট। অফিস খিলক্ষেত, ঢাকা।", home, home_ld))

    # ---------- সার্ভিস ----------
    body = phero([("/", "হোম"), (None, "সার্ভিস")], "আমরা যা যা করি", "পেজ চালানো থেকে ওয়েবসাইট, ছয় রকম কাজ। যেটা নিয়ে জানতে চান, সেটায় ক্লিক করুন।") + \
        f'<section class="sec tight"><div class="wrap">{svc_list()}</div></section>' + ask()
    urls.append(page("services/index.html", "services", "সার্ভিস | AH Marketing Agency", "ফেসবুক পেজ চালানো, মেটা অ্যাড, ওয়েবসাইট ও অনলাইন শপ, লোগো ও ব্র্যান্ডিং, রিল ও ভিডিও, অটোমেশন।", body))

    for s in SERVICES:
        others = "".join(f'<a href="/services/{o["slug"]}.html">{o["name"]}</a>' for o in SERVICES if o is not s)
        body = phero([("/", "হোম"), ("/services/", "সার্ভিস"), (None, s["name"])], s["h1"], s["intro"]) + f'''
<section class="sec tight"><div class="wrap detail">
<div class="prose">
<h2>কী কী করে দিই</h2><ul>{"".join(f"<li>{x}</li>" for x in s["does"])}</ul>
<h2>কাদের কাজে লাগে</h2><ul>{"".join(f"<li>{x}</li>" for x in s["who"])}</ul>
<p class="aside-note">{s["note"]}</p>
<h2>কাজটা যেভাবে এগোয়</h2>{steps()}
</div>
<aside><div class="price-box"><h3>খরচ</h3><p>{s["price"]}</p>
<a class="btn btn-p" href="{wa(f"আসসালামু আলাইকুম, {s['name']} নিয়ে জানতে চাই।")}" target="_blank" rel="noopener">কোটেশন চান</a>
<a class="btn btn-o" href="/pricing.html">সব প্যাকেজ দেখুন</a></div>
<div class="other"><h3>অন্য কাজগুলো</h3>{others}</div></aside>
</div></section>''' + ask()
        svc_ld = ld({"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["intro"], "provider": ORG_REF, "areaServed": "BD"})
        urls.append(page(f'services/{s["slug"]}.html', "services", f'{s["name"]} | AH Marketing Agency', s["short"], body, svc_ld))

    # ---------- দাম ----------
    body = phero([("/", "হোম"), (None, "দাম")], "প্যাকেজ ও দাম", "মাসে মাসে নিন, যখন খুশি বদলান বা বন্ধ করুন। কোনটা ঠিক বুঝতে না পারলে মেসেজ দিন, আমরা বলে দেব।") + f'''
<section class="sec tight"><div class="wrap">{cur_select()}{plans()}{offers()}</div></section>
<section class="sec mist"><div class="wrap"><div class="sec-head"><h2>একবারের কাজ</h2><p class="lead">মাসিক প্যাকেজ না নিয়েও এগুলো আলাদা করে করানো যায়।</p></div>{once()}
<p class="aside-note">বিজ্ঞাপনের বাজেট প্যাকেজের দামের বাইরে, সেটা সরাসরি ফেসবুক (মেটা)-তে যায়। বড় বা আলাদা ধরনের কাজের জন্য লিখিত কোটেশন দিই।</p></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>দাম নিয়ে যা জানতে চান</h2><p></p></div>{faq_list([FAQ[5], FAQ[6], FAQ[7], FAQ[4]])}</div></section>''' + ask("কোন প্যাকেজ নেবেন, ঠিক করতে পারছেন না?", "আপনার ব্যবসার কথা শুনে আমরাই বলে দেব। এর জন্য কোনো টাকা লাগে না।")
    urls.append(page("pricing.html", "pricing", "প্যাকেজ ও দাম | AH Marketing Agency", "Starter ৳৭,৫০০, Growth ৳১৪,৫০০, Pro ৳২৪,৫০০ প্রতি মাসে। লোগো, ওয়েবসাইট, অ্যাড সেটআপ আর রিল প্যাক আলাদা করেও নেওয়া যায়।", body))

    # ---------- আমরা কারা ----------
    body = phero([("/", "হোম"), (None, "আমরা কারা")], "খিলক্ষেতের একটা ছোট মার্কেটিং টিম", "ছোট আর মাঝারি ব্যবসার পেজ, অ্যাড, ওয়েবসাইট আর ভিডিওর কাজ করি। বড় বড় কথা না বলে কাজটা ঠিকমতো করাই আমাদের লক্ষ্য।") + f'''
<section class="sec tight"><div class="wrap detail"><div class="prose">
<h2>কেন এই কাজ করি</h2>
<p>অনেক ব্যবসায়ী মার্কেটিংয়ে টাকা খরচ করেন, কিন্তু জানেন না সেই টাকা কোথায় গেল। কেউ বলে "রিচ বাড়ছে", কেউ ভুয়া রিভিউ দিয়ে পেজ সাজায়। আমরা এর উল্টোটা করতে চেয়েছি: সোজা কথা, লিখিত দাম, আর পরিষ্কার হিসাব।</p>
<h2>হালাল মার্কেটিং বলতে কী বুঝি</h2>
<p>সহজ কথায়: মিথ্যা বলে বিক্রি করাই না। ভুয়া রিভিউ, বানানো অফার, কিংবা ইসলামী মূল্যবোধের সাথে যায় না এমন কিছুর প্রচার আমরা করি না। এতে হয়তো কিছু কাজ ছেড়ে দিতে হয়, সেটা আমরা মেনে নিয়েছি।</p>
<h2>কোথায় আছি</h2>
<p>অফিস {ADDR}। তবে কাজ পুরোটাই অনলাইনে হয়, তাই ঢাকার বাইরে বা দেশের বাইরে থেকেও আমাদের সাথে কাজ করা যায়।</p>
</div><aside><div class="price-box"><h3>দেখা করতে চান?</h3><p>আগে একবার ফোন বা WhatsApp করে আসুন, যাতে আমরা অফিসে থাকি।</p><a class="btn btn-p" href="tel:{TEL}">ফোন করুন</a><a class="btn btn-o" href="{WA}" target="_blank" rel="noopener">WhatsApp করুন</a></div></aside></div></section>
<section class="sec navy"><div class="wrap"><h2>চারটা কথা দিচ্ছি</h2><div class="promise">{"".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t,d in PROMISE)}</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>কাজটা যেভাবে এগোয়</h2><p></p></div>{steps()}</div></section>''' + ask()
    urls.append(page("about.html", "about", "আমরা কারা | AH Marketing Agency", "খিলক্ষেতের একটা ছোট ডিজিটাল মার্কেটিং টিম। লিখিত দাম, পরিষ্কার হিসাব, মিথ্যা বলে বিক্রি নয়।", body))

    # ---------- টিপস (ফাইলের নাম news.html রাখা হয়েছে, যাতে পুরনো শেয়ার-করা লিংক আর অটোমেশন অ্যাপ ঠিক থাকে) ----------
    body = phero([("/", "হোম"), (None, "টিপস")], "মার্কেটিং টিপস", "প্রতিদিন একটা করে ছোট লেখা: পেজ, অ্যাড আর বিক্রি নিয়ে যা আসলেই কাজে লাগে।") + \
        f'<section class="sec tight"><div class="wrap"><div class="chips" id="chips"></div><div id="feed"><p class="empty">লেখাগুলো আনা হচ্ছে…</p></div><p class="muted" style="margin-top:48px">দেশ-বিদেশের খবর পড়তে চাইলে দেখুন <a href="{NEWS}" target="_blank" rel="noopener">AH Marketing News</a>।</p></div></section>' + \
        ask("কোনো টিপস নিজের পেজে কাজে লাগাতে চান?", "পেজের লিংক পাঠান, কোথা থেকে শুরু করবেন বলে দেব।")
    urls.append(page("news.html", "tips", "মার্কেটিং টিপস | AH Marketing Agency", "ডিজিটাল মার্কেটিং, সোশ্যাল মিডিয়া আর ব্যবসার টিপস, প্রতিদিন।", body))

    # ---------- প্রশ্ন-উত্তর ----------
    faq_ld = ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]})
    body = phero([("/", "হোম"), (None, "প্রশ্ন-উত্তর")], "যা সবচেয়ে বেশি জিজ্ঞেস করেন", "এখানে উত্তর না পেলে সরাসরি জিজ্ঞেস করুন।") + \
        f'<section class="sec tight"><div class="wrap">{faq_list(FAQ)}</div></section>' + ask("আরও কিছু জানার আছে?", "WhatsApp-এ জিজ্ঞেস করুন।")
    urls.append(page("faq.html", "faq", "প্রশ্ন-উত্তর | AH Marketing Agency", "আমরা কী করি, হালাল মার্কেটিং মানে কী, ঢাকার বাইরে থেকে কাজ, দাম আর পেমেন্ট নিয়ে প্রশ্নের উত্তর।", body, faq_ld))

    # ---------- যোগাযোগ ----------
    opts = "".join(f'<option>{s["name"]}</option>' for s in SERVICES) + "".join(f'<option>{n} প্যাকেজ</option>' for n, *_ in PLANS)
    smap = json.dumps({x["slug"]: x["name"] for x in SERVICES}, ensure_ascii=False)
    body = phero([("/", "হোম"), (None, "যোগাযোগ")], "কথা বলি", "প্রথম আলাপে কোনো টাকা লাগে না। নিচের ফর্মটা পূরণ করলে লেখাটা WhatsApp-এ তৈরি হয়ে যাবে, আপনি শুধু পাঠাবেন।") + f'''
<section class="sec tight"><div class="wrap contact">
<form id="waform"><div class="row"><div><label for="name">আপনার নাম</label><input id="name" name="name" required autocomplete="name"></div><div><label for="phone">ফোন নম্বর</label><input id="phone" name="phone" type="tel" inputmode="tel" autocomplete="tel"></div></div>
<label for="biz">ব্যবসার নাম বা পেজের লিংক</label><input id="biz" name="biz">
<label for="service">কোন কাজ নিয়ে কথা বলতে চান?</label><select id="service" name="service"><option>এখনো ঠিক করিনি</option>{opts}</select>
<label for="msg">আর কিছু বলতে চাইলে</label><textarea id="msg" name="msg" rows="4"></textarea>
<button class="btn btn-wa" type="submit" style="margin-top:20px">{WA_SVG}WhatsApp-এ পাঠান</button>
<p class="muted" style="font-size:15px;margin-top:12px">বোতাম চাপলে WhatsApp খুলবে, মেসেজটা লেখা থাকবে। দেখে নিয়ে পাঠাবেন।</p></form>
<div><ul class="direct">
<li><small>ফোন ও WhatsApp</small><a href="tel:{TEL}">{PHONE}</a></li>
<li><small>ইমেইল</small><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><small>ফেসবুক</small><a href="{FB}" target="_blank" rel="noopener">facebook.com/itisahmarketing</a></li>
<li><small>অফিস</small><b>{ADDR}</b></li></ul>
<iframe class="map" title="অফিসের ম্যাপ: তালেরটেক, খিলক্ষেত" loading="lazy" src="https://www.google.com/maps?q=Taler+Tek,+Khilkhet,+Dhaka+1229&output=embed"></iframe></div>
</div></section>
<script>(function(){{var q=new URLSearchParams(location.search),s=document.getElementById("service"),m={smap};var v=q.get("plan")?q.get("plan")+" প্যাকেজ":m[q.get("service")];if(v)s.value=v;}})();</script>'''
    urls.append(page("contact.html", "contact", "যোগাযোগ | AH Marketing Agency", f"ফোন ও WhatsApp {PHONE}, ইমেইল {EMAIL}। অফিস {ADDR}।", body))

    # ---------- 404 ----------
    page("404.html", "", "পেজটি পাওয়া যায়নি | AH Marketing", "", phero([("/", "হোম")], "এই পেজটা নেই", "লিংকটা হয়তো পুরনো বা ভুল। নিচ থেকে যেখানে যেতে চান বেছে নিন।") +
         '<section class="sec tight"><div class="wrap" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-p" href="/">হোমপেজ</a><a class="btn btn-o" href="/services/">সার্ভিস</a><a class="btn btn-o" href="/news.html">টিপস</a></div></section>', noindex=True)

    # ---------- সাইটম্যাপ ----------
    # sitemap.xml ফাইলটা নিউজ-অটোমেশন অ্যাপ বদলে দেয়, তাই মূল সাইটের জন্য আলাদা ফাইল।
    extra = [SITE + "/en/", SITE + "/privacy.html", SITE + "/terms.html"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls + extra) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap-site.xml"), "w", encoding="utf-8").write(sm)
    print("built", len(urls), "pages")

if __name__ == "__main__": build()
